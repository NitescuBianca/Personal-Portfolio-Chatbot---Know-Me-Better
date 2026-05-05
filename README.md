# Portfolio AI Agent
In this project I built a conversational AI portfolio agent from scratch that mirrors the core architecture of Microsoft Copilot Studio, combining an intent router (similar to Topics), live API integration via the GitHub REST API (comparable to Power Automate HTTP actions), and an LLM-powered generative fallback (equivalent to the Generative Answers node). The application is implemented using a FastAPI backend, served locally with Uvicorn, and enhanced with dynamic responses powered by Google Gemini for freeform queries. It was deployed as a cloud-hosted service on Microsoft Azure Web Apps, with a CI/CD pipeline configured through GitHub Actions, resulting in a fully automated, publicly accessible “Know Me Better” portfolio chatbot accessible via a shareable link.

##Link to live website

https://knowmebetter-chatbot-haf6e3c4cucjcpae.polandcentral-01.azurewebsites.net
---

## Architecture

```
User → Chat UI (HTML/CSS/JS)
         → FastAPI backend (Azure Web App, Python 3.12)
              → Intent Router        (structured topic detection)
                   → GitHub REST API (live repo data)
                   → Gemini 2.5 Flash (open-ended LLM responses)
```

| Component | Copilot Studio Equivalent |
|---|---|
| Intent Router (`router.py`) | Topics (conversation flows) |
| GitHub API client (`github_client.py`) | Power Automate HTTP action |
| Gemini LLM fallback (`llm_client.py`) | Generative Answers node |
| Knowledge base (`knowledge.py`) | Agent instructions + Knowledge source |
| Azure Web App | Copilot Studio publish channel |

## Stack

- **Backend:** Python · FastAPI · httpx
- **LLM:** Google Gemini 2.5 Flash (via AI Studio API)
- **Data:** GitHub REST API (live repo fetch)
- **Hosting:** Azure Web App (Free F1 tier)
- **CI/CD:** GitHub Actions → Azure deploy on push to `main`

## Local Development

```bash
# 1. Clone and set up environment
git clone https://github.com/YOURUSERNAME/portfolio-agent.git
cd portfolio-agent
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 2. Set environment variable
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# 3. Run
uvicorn main:app --reload

# Open http://localhost:8000
```

## Deployment

Deployed via GitHub Actions on every push to `main`.  
See `.github/workflows/azure-deploy.yml` for the pipeline configuration.
