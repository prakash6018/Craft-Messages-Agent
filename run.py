# run.py — Entry point for the Founder Messaging Agent.
# Accepts a topic (text or voice file), runs the full pipeline,
# and outputs emails, social posts, and investor updates for all 4 audiences.

from __future__ import annotations

import json
import sys

from graph import build_graph
from transcribe import SUPPORTED_FORMATS, transcribe

# ── Sample topics to demonstrate the agent ────────────────────────────────────

SAMPLE_TOPICS = {
    "data_gap": (
        "Creators put 100 percent of their offerings online. Partners carry "
        "30 percent. There is zero visibility into what is actually driving demand. "
        "That is the gap we close — we capture first-party intent data before "
        "a customer even walks in and route it back as intelligence."
    ),
    "product_launch": (
        "We just launched our Smart Assistant — an AI-powered co-pilot for "
        "customers. It sits on a creator's website, guides customers through the "
        "catalog, captures what they respond to, and routes qualified leads to "
        "partners. It is like a 24/7 sales assistant that actually understands "
        "the brand."
    ),
    "partner_first": (
        "Every tech platform in our space treats partners as a fulfillment layer. "
        "We do the opposite. The personal moment between a customer and a partner "
        "is sacred. We send partners qualified leads with full context about "
        "what they want — so the team can do what they do best."
    ),
}


def _is_audio_file(arg: str) -> bool:
    """Check if the argument looks like a path to a supported audio file."""
    import os
    _, ext = os.path.splitext(arg)
    return ext.lower() in SUPPORTED_FORMATS


def run(topic: str | None = None) -> dict:
    """Run the full agent pipeline and return structured results."""

    topic = topic or SAMPLE_TOPICS["data_gap"]
    graph = build_graph()

    result = graph.invoke({
        "topic": topic,
        "context_brief": "",
        "core_insight": "",
        "customers": "",
        "partners": "",
        "community": "",
        "investors": "",
        "formatted_emails": "",
        "formatted_social": "",
        "formatted_investor_updates": "",
    })

    return {
        "core_insight": result["core_insight"],
        "customers": result["customers"],
        "partners": result["partners"],
        "community": result["community"],
        "investors": result["investors"],
        "formatted_emails": result["formatted_emails"],
        "formatted_social": result["formatted_social"],
        "formatted_investor_updates": result["formatted_investor_updates"],
    }


def main():
    # Parse args: run.py [topic_text | audio_file_path]
    topic = None

    args = sys.argv[1:]
    if args:
        raw_input = " ".join(args)

        if _is_audio_file(raw_input.strip()):
            audio_path = raw_input.strip()
            print(f"\n  Voice input detected: {audio_path}")
            print("  Transcribing with Whisper...")
            topic = transcribe(audio_path)
            print(f"  Transcript: \"{topic[:100]}{'...' if len(topic) > 100 else ''}\"")
        else:
            topic = raw_input

    print(f"\n  Topic: {(topic or SAMPLE_TOPICS['data_gap'])[:80]}...")
    print("  Generating emails + social posts + investor updates for all 4 audiences...")
    print(f"  Running 4-node pipeline (12 formatted outputs)...\n")

    output = run(topic)

    # ── Core Insight ───────────────────────────────────────────────────────
    print("=" * 64)
    print("  CORE INSIGHT")
    print("=" * 64)
    print(f"\n{output['core_insight']}\n")

    # ── Raw audience messages ──────────────────────────────────────────────
    print("=" * 64)
    print("  AUDIENCE MESSAGES (raw)")
    print("=" * 64)
    for audience in ["customers", "partners", "community", "investors"]:
        print(f"\n── {audience.upper()} ──")
        print(output[audience])

    # ── Formatted: Emails ──────────────────────────────────────────────────
    print("\n" + "=" * 64)
    print("  EMAILS")
    print("=" * 64)
    print(f"\n{output['formatted_emails']}")

    # ── Formatted: Social Posts ────────────────────────────────────────────
    print("\n" + "=" * 64)
    print("  SOCIAL POSTS")
    print("=" * 64)
    print(f"\n{output['formatted_social']}")

    # ── Formatted: Investor Updates ────────────────────────────────────────
    print("\n" + "=" * 64)
    print("  INVESTOR UPDATES")
    print("=" * 64)
    print(f"\n{output['formatted_investor_updates']}")

    # ── JSON dump ──────────────────────────────────────────────────────────
    print("\n" + "=" * 64)
    print("  JSON OUTPUT")
    print("=" * 64)
    structured = {
        "customers": output["customers"],
        "partners": output["partners"],
        "community": output["community"],
        "investors": output["investors"],
    }
    print(json.dumps(structured, indent=2))


if __name__ == "__main__":
    main()
