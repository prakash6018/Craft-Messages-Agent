# data.py — Data layer for the Founder Messaging Agent.
# Contains placeholder content that should be customized for your company.
# In production these would come from a CMS or database.

# ── Founder Voice Samples ─────────────────────────────────────────────────────
# Real quotes and paraphrased writing that capture how the founder speaks.
# The LLM uses these as style anchors.

FOUNDER_VOICE_SAMPLES = [
    (
        "I spent years working in this industry before starting the company. "
        "I saw the same problems over and over — fragmented data, misaligned "
        "incentives, and customers who deserved better."
    ),
    (
        "The market is large but underserved by technology. Most players rely "
        "on outdated workflows and gut instinct. We bring data-driven clarity "
        "to decisions that used to be guesswork."
    ),
    (
        "We are not building another generic SaaS tool. We are building a "
        "platform that understands the nuances of this industry — because "
        "we lived in it before we built for it."
    ),
    (
        "Technology should bring people closer, not replace them. Every feature "
        "we ship is designed to strengthen relationships, not automate them away."
    ),
    (
        "Our partners are the foundation of this ecosystem. They are not a "
        "distribution channel to be optimized — they are the experience. "
        "Everything we build starts with protecting that relationship."
    ),
    (
        "We learned that customers want visibility, partners need support not "
        "more management tools, and story drives the purchase. Connected "
        "experiences outperform static marketing every time."
    ),
]

# ── Messaging Framework ───────────────────────────────────────────────────────
# Core brand pillars and positioning. Customize these for your company.

MESSAGING_FRAMEWORK = {
    "mission": (
        "To empower businesses with intelligent tools that turn fragmented "
        "data into clear, actionable decisions."
    ),
    "tagline": "Start Where You Are. Grow With Clarity.",
    "what_we_are": (
        "An AI-powered intelligence platform that helps businesses understand "
        "demand, connect with the right partners, and grow with confidence. "
        "We close the data gap between what creators produce, what partners "
        "carry, and what customers actually want."
    ),
    "core_problem": (
        "Creators showcase 100% of their offerings online. Partners carry "
        "only 30%. There is 0% visibility into what is actually driving demand. "
        "Customers are overwhelmed. Partners burn out. Creators overproduce "
        "and lose control of their brand narrative."
    ),
    "values": {
        "confidence_is_the_outcome": (
            "We reduce overwhelm to build clarity. Every feature we ship "
            "should make someone more confident in their next decision."
        ),
        "technology_supports_human_connection": (
            "AI guides rather than replaces relationships. The human "
            "connection between a customer and a partner is sacred — we protect it."
        ),
        "partner_first_always": (
            "Partners are the ecosystem's foundation. They are the experience, "
            "not a distribution channel to optimize. We build for them first."
        ),
        "story_leads_strategy": (
            "We honor the meaning behind products and experiences. Data without "
            "story is just noise."
        ),
        "alignment_creates_shared_wins": (
            "When creators, partners, and customers are aligned, everyone wins. "
            "Misalignment is where the industry breaks."
        ),
    },
    "product_tiers": {
        "starter": {
            "name": "Starter",
            "price": "$500-$1,500/month",
            "features": [
                "AI-powered product experience — live in days",
                "Standalone tool to test customer preferences",
                "Insights into regional demand patterns",
                "First-party data from your marketing traffic",
            ],
        },
        "growth": {
            "name": "Growth",
            "price": "Custom pricing",
            "features": [
                "Full intelligence platform with first-party data capture",
                "AI-assisted partner activation",
                "Qualified lead routing to partners with full context",
                "Custom playbooks for scaling partnerships",
                "AI Agent capabilities",
            ],
        },
    },
    "key_product": {
        "name": "Smart Assistant",
        "description": (
            "An AI-powered shopping co-pilot that lives on your website, "
            "guides customers through your offerings, captures intent data, "
            "and routes qualified leads to the right partners."
        ),
    },
    "traction": {
        "accelerator": "Startup Accelerator Program",
        "recognitions": [
            "Industry Award Finalist",
            "Founder Collective Member",
            "Tech Summit Speaker",
        ],
        "partners": [
            "Partner A",
            "Partner B",
            "Partner C",
        ],
    },
}

# ── Content Library ───────────────────────────────────────────────────────────
# Past content pieces that represent your thought leadership.

CONTENT_LIBRARY = [
    {
        "title": "The Data Gap in Our Industry",
        "type": "thought_leadership",
        "audience": "investors",
        "summary": (
            "Our industry has a massive addressable market but runs on gut "
            "instinct. Creators have no demand signals. Partners reorder based "
            "on what sold last season, not what customers are searching for now. "
            "Our platform captures first-party intent data at the top of the "
            "funnel — before the customer even walks in — and routes it back "
            "to creators and partners as actionable intelligence."
        ),
    },
    {
        "title": "Why Partner-First Matters",
        "type": "email",
        "audience": "partners",
        "summary": (
            "Every tech platform in our industry treats partners as a "
            "fulfillment layer. We do the opposite. We believe the partner "
            "experience is the product — the personal touch, the expert "
            "guidance, the moment a customer feels understood. Our AI routes "
            "qualified customers to you with context about what they want, "
            "so your team can do what they do best."
        ),
    },
    {
        "title": "A Creator-Led Journey",
        "type": "blog",
        "audience": "customers",
        "summary": (
            "You pour everything into your product. Then you put it online "
            "and hope the right people find it. Our platform flips that. The AI "
            "learns what customers respond to, surfaces regional demand "
            "patterns, and helps you build partnerships based on real data — "
            "not cold emails and trade show small talk."
        ),
    },
    {
        "title": "Finding What Fits Your Story",
        "type": "blog",
        "audience": "community",
        "summary": (
            "You have been browsing for months and saved hundreds of options. "
            "You are more confused than when you started. That is not your "
            "fault — the industry made it this way. Our AI co-pilot helps you "
            "understand what you actually want, then connects you with a "
            "partner who carries it. Less browsing, more clarity."
        ),
    },
    {
        "title": "Smart Assistant Launch Announcement",
        "type": "product_update",
        "audience": "all",
        "summary": (
            "Today we are launching our Smart Assistant — an AI-powered "
            "co-pilot. It sits on a creator's website and guides customers "
            "through their offerings, captures intent data, and routes "
            "qualified leads to partners. For creators, it is like having a "
            "24/7 sales assistant that actually understands your brand."
        ),
    },
    {
        "title": "From Industry Insider to Tech Founder",
        "type": "founder_story",
        "audience": "investors",
        "summary": (
            "I worked in this industry for years. I watched customers come "
            "in overwhelmed after months of online browsing. I watched "
            "creators struggle to get discovered. I watched partners burn "
            "out trying to find fresh inventory. When I decided to make a "
            "change, I couldn't walk away from those patterns. This platform "
            "is the tool I wish I had — and the intelligence layer this "
            "industry never knew it needed."
        ),
    },
]

# ── Industry Articles ─────────────────────────────────────────────────────────
# Current industry context the agent can reference for timely messaging.

INDUSTRY_ARTICLES = [
    {
        "title": "The Rise of Independent Creators",
        "source": "Industry Publication",
        "url": "https://example.com/indie-creators",
        "key_insight": (
            "Independent creators grew 34% in 2024, but most still struggle "
            "with distribution. Trade shows remain the primary channel, "
            "costing $15-30K per event with inconsistent ROI."
        ),
    },
    {
        "title": "Partner Retail in 2025: Curation Over Volume",
        "source": "Retail Dive",
        "url": "https://example.com/retail-curation",
        "key_insight": (
            "Partners that differentiate through exclusive brands see 2.3x "
            "higher customer lifetime value. The challenge: finding and "
            "vetting those brands at scale without adding headcount."
        ),
    },
    {
        "title": "What Modern Customers Actually Want",
        "source": "Industry Insights",
        "url": "https://example.com/modern-customers",
        "key_insight": (
            "72% of customers say they want a 'unique' product but 68% end "
            "up buying from a top-10 brand — not by choice, but because "
            "that is what stores carry. The discovery gap is real."
        ),
    },
    {
        "title": "AI in Vertical Commerce: Why Niche Wins",
        "source": "Tech Blog",
        "url": "https://example.com/vertical-ai",
        "key_insight": (
            "Vertical AI platforms in fragmented industries capture more "
            "value than horizontal tools because domain expertise compounds. "
            "First-party data moats are strongest when the AI understands "
            "the emotional and commercial context of the purchase."
        ),
    },
    {
        "title": "The Industry's Data Problem",
        "source": "Market Research",
        "url": "https://example.com/data-problem",
        "key_insight": (
            "Less than 5% of brands in this space use first-party data to "
            "inform product or distribution decisions. Most rely on trade "
            "show feedback and buyer intuition — a model that hasn't "
            "changed in 30 years."
        ),
    },
]
