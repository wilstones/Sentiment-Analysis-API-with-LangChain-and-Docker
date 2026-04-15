# 🧠 Sentiment Analysis API

A production-ready REST API that analyzes the **sentiment** of any text — returning a label (*positive*, *negative*, or *neutral*), a confidence score, a plain-English explanation, and the key phrases that drove the classification.

Built with **FastAPI**, **LangChain**, and **Groq (free)**, packaged with **Docker**, and tracked with **Git**.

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
  │     └─► ChatGroq (llama-3.1-8b)    │
  │             └─► JsonOutputParser    │
  └─────────────────────────────────────┘
        │
        ▼
   JSON Response
   { sentiment, confidence, explanation, key_phrases }
```

---

## 🪟 Windows Quick Start

### Prerequisites

Install these before you begin:

| Tool | Download | Notes |
|---|---|---|
| Python 3.11+ | https://www.python.org/downloads/ | ✅ Check **"Add Python to PATH"** |
| Git | https://git-scm.com/download/win | Use default options |
| Docker Desktop | https://www.docker.com/products/docker-desktop/ | Optional — only needed for Docker option |

---

### Get a Free API Key (required)

1. Go to **https://console.groq.com**
2. Sign up for a free account (no credit card needed)
3. Click **API Keys** → **Create API Key**
4. Copy the key — it starts with `gsk_`

---

### Option A — One-click scripts (easiest)

```
1. Download or clone this repo
2. Double-click setup.bat
3. Edit .env and set:  GROQ_API_KEY=gsk_your-key-here
4. Double-click run.bat
```

Or with PowerShell:
```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
.\start.ps1
```

---

### Option B — Docker Desktop (recommended)

```cmd
git clone https://github.com/YOUR_USERNAME/sentiment-api.git
cd sentiment-api

copy .env.example .env
notepad .env
REM Set GROQ_API_KEY=gsk_your-key-here

docker compose up --build
```

API will be live at http://localhost:8000

---

### Option C — Manual Command Prompt

```cmd
python -m venv .venv
.venv\Scripts\activate

pip install -r requirements.txt

set GROQ_API_KEY=gsk_your-key-here

uvicorn app.main:app --reload --port 8000
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root (copy from `.env.example`):

```
GROQ_API_KEY=gsk_your-key-here
```

Get a free key at [console.groq.com](https://console.groq.com) — no credit card required.

> ⚠️ Never commit `.env` to Git — it is already listed in `.gitignore`.

---

## 🔌 API Reference

### `POST /analyze-sentiment`

**Request**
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

### `GET /health`
Returns `{"status": "ok"}` — used by Docker's HEALTHCHECK.

### `GET /docs`
Interactive Swagger UI — open in your browser to test without writing any code.

---

## 🧪 Testing on Windows

**Browser (easiest):** Open http://localhost:8000/docs

**PowerShell:**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/analyze-sentiment" `
  -Method POST -ContentType "application/json" `
  -Body '{"text": "I love this product!"}'
```

**Command Prompt:**
```cmd
curl -X POST http://localhost:8000/analyze-sentiment ^
  -H "Content-Type: application/json" ^
  -d "{\"text\": \"I love this product!\"}"
```

---

## 📁 Project Structure

```
sentiment-api/
├── app/
│   └── main.py            # FastAPI app + LangChain chain
├── Dockerfile             # Multi-stage Docker build
├── docker-compose.yml     # One-command Docker deployment
├── requirements.txt       # Python dependencies
├── setup.bat              # Windows: first-time setup
├── run.bat                # Windows: start the server
├── start.ps1              # Windows: PowerShell all-in-one
├── .env.example           # API key template
├── .gitignore
└── README.md
```

---

## 🐳 Docker Details

The `Dockerfile` uses a two-stage build: a **builder** stage installs all Python packages, and a **runtime** stage copies only the app and packages, running as a **non-root user**. A `HEALTHCHECK` is included for orchestrators.

```cmd
REM Build and start
docker compose up --build

REM Stop
docker compose down

REM View logs
docker compose logs

REM Restart without rebuilding
docker compose up
```

---

## ⚠️ Common Windows Issues

| Problem | Fix |
|---|---|
| `python` not recognized | Reinstall Python and check "Add Python to PATH" |
| `uvicorn` not found | Activate venv first: `.venv\Scripts\activate` |
| PowerShell script blocked | Run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` |
| Port 8000 in use | Change port: `uvicorn app.main:app --port 8001` |
| Docker not starting | Open Docker Desktop and wait for the whale icon in the taskbar |
| `.env` file not found | Make sure the file is named `.env` not `env` — rename with: `rename env .env` |
| API key invalid | Make sure `.env` contains `GROQ_API_KEY=gsk_...` with no spaces or quotes |

---

## 📝 Suggested Git Commits

```
feat: initial project scaffold (FastAPI + requirements)
feat: add LangChain sentiment chain with Groq
feat: add Dockerfile and docker-compose
feat: add Windows setup scripts
docs: add README with setup guide
```

---

## 📄 License

MIT
