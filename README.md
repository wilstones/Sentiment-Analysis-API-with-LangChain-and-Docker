# 🧠 Sentiment Analysis API

A production-ready REST API that analyzes the **sentiment** of any text — returning a label (*positive*, *negative*, or *neutral*), a confidence score, a plain-English explanation, and the key phrases that drove the classification.

Built with **FastAPI**, **LangChain**, and **Claude (Anthropic)**, packaged with **Docker**, and tracked with **Git**.

---

## 📐 Architecture

```
User Request (POST /analyze-sentiment)
        │
        ▼
   FastAPI app
        │
        ▼
  LangChain Chain
  ┌─────────────────────────────────────┐
  │  ChatPromptTemplate                 │
  │     └─► ChatAnthropic (claude)      │
  │             └─► JsonOutputParser    │
  └─────────────────────────────────────┘
        │
        ▼
   JSON Response
   { sentiment, confidence, explanation, key_phrases }
```

---

## 🚀 Quick Start

### Option A — Docker (recommended)

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/sentiment-api.git
cd sentiment-api

# 2. Add your API key
cp .env.example .env
# Edit .env and set ANTHROPIC_API_KEY=sk-ant-...

# 3. Build & run
docker compose up --build

# API is now live at http://localhost:8000
```

### Option B — Local Python

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

export ANTHROPIC_API_KEY=sk-ant-...

uvicorn app.main:app --reload --port 8000
```

---

## 🔌 API Reference

### `POST /analyze-sentiment`

Analyze the sentiment of a piece of text.

**Request body**
```json
{ "text": "I absolutely love this product!" }
```

**Response**
```json
{
  "sentiment":    "positive",
  "confidence":   "high",
  "explanation":  "The text expresses strong enthusiasm and satisfaction toward the product.",
  "key_phrases":  ["absolutely love", "this product"]
}
```

| Field | Type | Values |
|---|---|---|
| `sentiment` | string | `positive` · `negative` · `neutral` |
| `confidence` | string | `high` · `medium` · `low` |
| `explanation` | string | 1-2 sentence reasoning |
| `key_phrases` | string[] | 1-3 phrases driving the classification |

---

### `GET /health`

Returns `{"status": "ok"}` — used by Docker's `HEALTHCHECK`.

### `GET /docs`

Interactive Swagger UI — open in your browser to explore and test the API.

---

## 🧪 Sample Requests

```bash
# Positive
curl -s -X POST http://localhost:8000/analyze-sentiment \
  -H "Content-Type: application/json" \
  -d '{"text": "I love this! Best purchase I have ever made."}' | python -m json.tool

# Negative
curl -s -X POST http://localhost:8000/analyze-sentiment \
  -H "Content-Type: application/json" \
  -d '{"text": "Terrible experience. Would not recommend to anyone."}' | python -m json.tool

# Neutral
curl -s -X POST http://localhost:8000/analyze-sentiment \
  -H "Content-Type: application/json" \
  -d '{"text": "The package arrived on Tuesday."}' | python -m json.tool
```

---

## 📁 Project Structure

```
sentiment-api/
├── app/
│   └── main.py            # FastAPI app + LangChain chain
├── Dockerfile             # Multi-stage Docker build
├── docker-compose.yml     # One-command local deployment
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variable template
├── .gitignore
└── README.md
```

---

## 🐳 Docker Details

The `Dockerfile` uses a **two-stage build**:

1. **Builder stage** — installs all Python packages into `/install`
2. **Runtime stage** — copies only the installed packages + app source, runs as a **non-root user** for security

A `HEALTHCHECK` is configured so Docker and orchestrators (Kubernetes, ECS, etc.) know when the container is ready.

---

## 🔑 Environment Variables

| Variable | Required | Description |
|---|---|---|
| `ANTHROPIC_API_KEY` | ✅ | Your Anthropic API key (`sk-ant-...`) |

Get a key at [console.anthropic.com](https://console.anthropic.com).

---

## 📝 Git Commit History (suggested workflow)

```
feat: initial project scaffold (FastAPI + requirements)
feat: add LangChain sentiment chain with Claude
feat: add Dockerfile and docker-compose
docs: add README and .env.example
```

---

## 📄 License

MIT
"# Sentiment-Analysis-API-with-LangChain-and-Docker" 
