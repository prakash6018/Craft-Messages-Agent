# Founder Messaging Agent

A LangGraph-powered agent that takes a founder's raw topic, enriches it with the company's content library, messaging framework, and industry data, then produces ready-to-use copy for four audiences in three output formats.

## Architecture

```
            ┌─────────────────┐
            │   Founder Topic  │
            └────────┬────────┘
                     ▼
         ┌───────────────────────┐
Node 1   │   Assemble Context    │  pulls from content library, articles,
         │                       │  messaging framework, voice samples
         └───────────┬───────────┘
                     ▼
         ┌───────────────────────┐
Node 2   │   Extract Insight     │  distils into core insight
         │                       │  in founder voice
         └───────────┬───────────┘
                     ▼
         ┌───────────────────────┐
Node 3   │  Translate for        │  rewrites for Customers,
         │  Audiences            │  Partners, Community, Investors
         └───────────┬───────────┘
                     ▼
         ┌───────────────────────┐
Node 4   │   Format Output       │  shapes into email, social post,
         │                       │  or investor update
         └───────────┬───────────┘
                     ▼
            ┌─────────────────┐
            │  Structured JSON │
            └─────────────────┘
```

## Data Layer

The agent draws from mock data in `data.py`:

- **Founder Voice Samples** — writing samples that anchor the LLM's style
- **Messaging Framework** — mission, pillars, differentiators, traction numbers
- **Content Library** — past emails, thought leadership, guides, blog posts
- **Industry Articles** — current market data and insights

## Setup

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Add your OpenAI key
cp .env.example .env
# Edit .env and replace your_key_here with your actual key
```

## Usage

```bash
# Default: sample "data_gap" topic
python run.py

# Custom topic
python run.py "We just launched a new AI-powered feature for partners"
python run.py "Our customer retention hit 89 percent this quarter"
```

## Web UI

```bash
# Start both backend and frontend
./start.sh
# Backend  → http://localhost:8000
# Frontend → http://localhost:5173
```

## Output Formats

| Format            | Description                        | Target Length |
| ----------------- | ---------------------------------- | ------------- |
| `email`           | Subject + body + CTA + sign-off    | ~200 words    |
| `social`          | LinkedIn/Instagram post            | ~150 words    |
| `investor_update` | Data-led update section            | ~250 words    |

## Project Structure

| File               | Purpose                                          |
| ------------------ | ------------------------------------------------ |
| `run.py`           | Entry point — accepts topic + format              |
| `graph.py`         | LangGraph workflow (4-node pipeline)              |
| `nodes.py`         | Graph nodes: context, insight, translate, format  |
| `state.py`         | TypedDict state schema                            |
| `llm.py`           | Centralised LLM configuration                     |
| `prompts.py`       | Voice profile, audience tones, format templates   |
| `data.py`          | Mock content library, framework, articles         |
| `api.py`           | FastAPI backend server                            |
| `transcribe.py`    | Whisper voice-to-text                             |
| `start.sh`         | Launches backend + frontend                       |
| `frontend/`        | React + Vite web interface                        |
| `requirements.txt` | Python dependencies                               |

## Customization

To adapt this agent for your company:

1. **`data.py`** — Replace voice samples, messaging framework, content library, and industry articles with your own
2. **`prompts.py`** — Update the founder voice profile and audience tone definitions
3. **`frontend/src/index.css`** — Adjust the CSS custom properties for your brand colors
