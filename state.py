# state.py — Defines the shared state schema for the LangGraph workflow.
# Uses TypedDict so LangGraph can track data flowing between nodes.

from __future__ import annotations

from typing import TypedDict


class AgentState(TypedDict):
    """Full state passed through the LangGraph workflow."""

    # ── Inputs ────────────────────────────────────────────────────────────
    # Raw topic or idea from the founder
    topic: str

    # ── Context Assembly (populated by context node) ──────────────────────
    # Relevant content pulled from the library, articles, and framework
    context_brief: str

    # ── Insight Extraction (populated by insight node) ────────────────────
    # Core insight distilled in founder voice
    core_insight: str

    # ── Audience Messages (populated by translation node) ─────────────────
    customers: str
    partners: str
    community: str
    investors: str

    # ── Formatted Outputs (populated by formatting node) ──────────────────
    # All three formats generated in a single run
    formatted_emails: str
    formatted_social: str
    formatted_investor_updates: str
