from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
import os

# Load .env file from the project root (one level up from /app)
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

app = FastAPI(
    title="Sentiment Analysis API",
    description="Analyze text sentiment using LangChain + Claude",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Pydantic Models ---

class AnalyzeRequest(BaseModel):
    text: str

    class Config:
        json_schema_extra = {
            "example": {"text": "I absolutely love this product, it changed my life!"}
        }

class AnalyzeResponse(BaseModel):
    sentiment: str       # "positive" | "negative" | "neutral"
    confidence: str      # "high" | "medium" | "low"
    explanation: str
    key_phrases: list[str]

# --- LangChain Chain ---

SYSTEM_PROMPT = """You are a sentiment analysis expert. Analyze the sentiment of the provided text and respond ONLY with valid JSON — no markdown, no extra text.

The JSON must follow this exact schema:
{{
  "sentiment": "<positive|negative|neutral>",
  "confidence": "<high|medium|low>",
  "explanation": "<one or two sentence explanation>",
  "key_phrases": ["<phrase1>", "<phrase2>"]
}}

Rules:
- "sentiment" must be exactly one of: positive, negative, neutral
- "confidence" must be exactly one of: high, medium, low
- "key_phrases" should list 1–3 words or short phrases that drove the classification
- Do NOT wrap the JSON in backticks or any other formatting
"""

HUMAN_PROMPT = "Analyze the sentiment of this text:\n\n{text}"

def build_chain():
    llm = ChatAnthropic(
        model="claude-sonnet-4-20250514",
        api_key=os.environ.get("ANTHROPIC_API_KEY"),
        temperature=0,
        max_tokens=512,
    )
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", HUMAN_PROMPT),
    ])
    parser = JsonOutputParser()
    return prompt | llm | parser

chain = build_chain()

# --- Endpoints ---

@app.get("/")
def root():
    return {
        "service": "Sentiment Analysis API",
        "version": "1.0.0",
        "endpoints": {
            "POST /analyze-sentiment": "Analyze the sentiment of text",
            "GET /health": "Health check",
            "GET /docs": "Interactive API docs (Swagger UI)"
        }
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze-sentiment", response_model=AnalyzeResponse)
async def analyze_sentiment(body: AnalyzeRequest):
    text = body.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="'text' field must not be empty.")
    if len(text) > 5000:
        raise HTTPException(status_code=400, detail="Text must be 5000 characters or fewer.")

    try:
        result = await chain.ainvoke({"text": text})
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"LLM error: {str(e)}")

    # Validate sentiment value
    if result.get("sentiment") not in ("positive", "negative", "neutral"):
        result["sentiment"] = "neutral"
    if result.get("confidence") not in ("high", "medium", "low"):
        result["confidence"] = "medium"

    return AnalyzeResponse(
        sentiment=result["sentiment"],
        confidence=result.get("confidence", "medium"),
        explanation=result.get("explanation", ""),
        key_phrases=result.get("key_phrases", []),
    )
