# nodes.py — Each function is a LangGraph node.
# Pipeline: assemble_context → extract_insight → translate_for_audiences → format_output
#
# Nodes receive the full AgentState dict and return a partial dict containing
# only the keys they update.

from __future__ import annotations

from langchain_core.prompts import ChatPromptTemplate

from data import (
    CONTENT_LIBRARY,
    FOUNDER_VOICE_SAMPLES,
    INDUSTRY_ARTICLES,
    MESSAGING_FRAMEWORK,
)
from llm import llm
from prompts import (
    AUDIENCE_TONES,
    AUDIENCE_TRANSLATION_PROMPT,
    CONTEXT_ASSEMBLY_PROMPT,
    FORMAT_ADAPTATION_PROMPT,
    FOUNDER_VOICE,
    INSIGHT_EXTRACTION_PROMPT,
    OUTPUT_FORMATS,
)
from state import AgentState


# ── Helpers to serialise data for prompt injection ───────────────────────────

def _format_framework() -> str:
    fw = MESSAGING_FRAMEWORK
    lines = [
        f"Mission: {fw['mission']}",
        f"Tagline: {fw['tagline']}",
        f"What We Are: {fw['what_we_are']}",
        f"Core Problem: {fw['core_problem']}",
    ]
    for name, text in fw["values"].items():
        lines.append(f"Value ({name}): {text}")
    for tier_key, tier in fw["product_tiers"].items():
        features = "; ".join(tier["features"])
        lines.append(f"Product — {tier['name']} ({tier['price']}): {features}")
    product = fw["key_product"]
    lines.append(f"Key Product — {product['name']}: {product['description']}")
    traction = fw["traction"]
    lines.append(f"Accelerator: {traction['accelerator']}")
    lines.append(f"Recognitions: {', '.join(traction['recognitions'])}")
    lines.append(f"Partners: {', '.join(traction['partners'])}")
    return "\n".join(lines)


def _format_library() -> str:
    return "\n\n".join(
        f"[{item['type'].upper()} — {item['audience']}] {item['title']}\n{item['summary']}"
        for item in CONTENT_LIBRARY
    )


def _format_articles() -> str:
    return "\n\n".join(
        f"[{a['source']}] {a['title']}\n{a['key_insight']}"
        for a in INDUSTRY_ARTICLES
    )


def _format_voice_samples() -> str:
    return "\n\n".join(f'"{sample}"' for sample in FOUNDER_VOICE_SAMPLES)


# ── Node 1: Context Assembly ─────────────────────────────────────────────────

def assemble_context(state: AgentState) -> dict:
    """Pull relevant context from the content library, articles, and framework."""

    prompt = ChatPromptTemplate.from_template(CONTEXT_ASSEMBLY_PROMPT)
    chain = prompt | llm
    response = chain.invoke({
        "topic": state["topic"],
        "messaging_framework": _format_framework(),
        "content_library": _format_library(),
        "industry_articles": _format_articles(),
        "voice_samples": _format_voice_samples(),
    })
    return {"context_brief": response.content.strip()}


# ── Node 2: Insight Extraction ───────────────────────────────────────────────

def extract_insight(state: AgentState) -> dict:
    """Distil the topic + context into a concise core insight in founder voice."""

    prompt = ChatPromptTemplate.from_template(INSIGHT_EXTRACTION_PROMPT)
    chain = prompt | llm
    response = chain.invoke({
        "founder_voice": FOUNDER_VOICE,
        "topic": state["topic"],
        "context_brief": state["context_brief"],
    })
    return {"core_insight": response.content.strip()}


# ── Node 3: Audience Translation ─────────────────────────────────────────────

def translate_for_audiences(state: AgentState) -> dict:
    """Rewrite the core insight for each of the four target audiences."""

    prompt = ChatPromptTemplate.from_template(AUDIENCE_TRANSLATION_PROMPT)
    chain = prompt | llm

    results = {}
    for audience, tone in AUDIENCE_TONES.items():
        response = chain.invoke({
            "founder_voice": FOUNDER_VOICE,
            "audience_tone": tone,
            "core_insight": state["core_insight"],
            "context_brief": state["context_brief"],
        })
        results[audience] = response.content.strip()

    return results


# ── Node 4: Format Adaptation ────────────────────────────────────────────────
# Generates all three formats (email, social, investor update) for every audience.

# Map format keys to their state field names
_FORMAT_STATE_KEYS = {
    "email": "formatted_emails",
    "social": "formatted_social",
    "investor_update": "formatted_investor_updates",
}

_FORMAT_LABELS = {
    "email": "EMAIL",
    "social": "SOCIAL POST",
    "investor_update": "INVESTOR UPDATE",
}

AUDIENCE_KEYS = ["customers", "partners", "community", "investors"]


def format_output(state: AgentState) -> dict:
    """Shape each audience message into all three output formats."""

    prompt = ChatPromptTemplate.from_template(FORMAT_ADAPTATION_PROMPT)
    chain = prompt | llm

    results = {}

    for fmt_key, state_key in _FORMAT_STATE_KEYS.items():
        format_instructions = OUTPUT_FORMATS[fmt_key]
        label = _FORMAT_LABELS[fmt_key]
        sections = []

        for audience in AUDIENCE_KEYS:
            tone = AUDIENCE_TONES[audience]
            message = state[audience]
            response = chain.invoke({
                "founder_voice": FOUNDER_VOICE,
                "audience_tone": tone,
                "format_instructions": format_instructions,
                "audience_message": message,
                "context_brief": state["context_brief"],
            })
            sections.append(
                f"══ {audience.upper()} ({label}) ══\n\n{response.content.strip()}"
            )

        results[state_key] = "\n\n\n".join(sections)

    return results
