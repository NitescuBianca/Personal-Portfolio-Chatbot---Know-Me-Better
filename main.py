import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv

from router import detect_intent
from github_client import fetch_repos, format_repos
from llm_client import ask_gemini
from knowledge import INFO, SYSTEM_PROMPT

# Load .env file for local tests
load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Request / Response models


class ChatRequest(BaseModel):
    message: str
    history: list[dict] = []  # [{ "role": "user"|"assistant", "content": "..." }]


class ChatResponse(BaseModel):
    response: str
    intent: str


# App setup


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Portfolio Agent starting up...")
    yield
    logger.info("Portfolio Agent shutting down.")


app = FastAPI(
    title="Portfolio Agent",
    description="AI-powered portfolio chatbot with live GitHub integration.",
    version="1.0.0",
    lifespan=lifespan,
)


# Chat endpoint


@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    """
    Main chat endpoint. Detects intent and routes to the appropriate handler:
    - Structured intents → deterministic responses (fast, no LLM cost)
    - FALLBACK intent    → Gemini LLM generates a response
    """
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    intent = detect_intent(req.message)
    logger.info(f"Intent detected: {intent} | Message: {req.message[:60]}")

    response = ""

    # PROJECTS: fetches live GitHub repos
    if intent == "PROJECTS":
        try:
            repos = await fetch_repos()
            repo_text = format_repos(repos)
            response = f"Here are my latest GitHub projects:\n\n{repo_text}"
        except Exception as e:
            logger.warning(f"GitHub API failed: {e}")
            fallback = "\n".join(
                f"• **{p['name']}**: {p['description']}" for p in INFO["projects"]
            )
            response = (
                f"Here are my projects (live GitHub data temporarily unavailable):\n\n"
                f"{fallback}\n\nFull list: {INFO['github_url']}"
            )

    # SKILLS: return tech stack
    elif intent == "SKILLS":
        lines = []
        for category, items in INFO["skills"].items():
            lines.append(f"**{category}**")
            lines.extend(f"• {item}" for item in items)
            lines.append("")
        response = "Here's my tech stack and expertise:\n\n" + "\n".join(lines).strip()

    # CONTACT: return contact details
    elif intent == "CONTACT":
        response = (
            f"Here's how to reach me:\n\n"
            f"• **Email:** {INFO['email']}\n"
            f"• **Phone:** {INFO['phone']}\n"
            f"• **LinkedIn:** {INFO['linkedin']}\n"
            f"• **GitHub:** {INFO['github_url']}\n"
            f"• **Location:** {INFO['location']}"
        )

    # ABOUT: bio from INFO
    elif intent == "ABOUT":
        exp = INFO["experience"][0]  # most recent role
        response = (
            f"I'm **{INFO['name']}**, a {INFO['role']}.\n\n"
            f"{INFO['summary']}\n\n"
            f"Most recently I worked as **{exp['role']}** at **{exp['company']}** "
            f"({exp['period']}). Ask me about my projects, skills, or how to get in touch!"
        )

    # FALLBACK: LLM-generated response
    else:
        try:
            response = await ask_gemini(SYSTEM_PROMPT, req.history, req.message)
        except Exception as e:
            logger.error(f"Gemini API failed: {e}")
            response = (
                "I'm having trouble connecting to my AI backend right now. "
                f"Please try again in a moment, or reach me directly at {INFO['email']}."
            )

    return ChatResponse(response=response, intent=intent)


# Azure heartbeat


@app.get("/health")
async def health():
    return {"status": "ok", "agent": INFO["name"]}


# Serve the frontend

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def root():
    return FileResponse("static/index.html")
