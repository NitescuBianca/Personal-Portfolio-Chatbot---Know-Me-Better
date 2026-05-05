INTENTS = {
    "PROJECTS": [
        "project",
        "github",
        "repo",
        "built",
        "portfolio",
        "what have you made",
        "show me",
        "code",
        "work you",
    ],
    "SKILLS": [
        "skill",
        "tech",
        "stack",
        "know",
        "experience",
        "language",
        "framework",
        "tool",
        "what can you",
        "good at",
    ],
    "CONTACT": [
        "contact",
        "reach",
        "email",
        "linkedin",
        "hire",
        "available",
        "connect",
        "get in touch",
        "work with",
    ],
    "ABOUT": [
        "who are you",
        "about you",
        "background",
        "introduce",
        "tell me about",
        "who is",
        "your story",
    ],
}


def detect_intent(message: str) -> str:
    """
    Returns the detected intent name, or 'FALLBACK' if no pattern matches.
    FALLBACK routes to the LLM for a generative response.
    """
    lower = message.lower()
    for intent_name, patterns in INTENTS.items():
        if any(pattern in lower for pattern in patterns):
            return intent_name
    return "FALLBACK"
