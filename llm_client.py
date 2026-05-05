import os
import httpx

# Gemini API endpoint
GEMINI_API_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    "gemini-2.5-flash:generateContent"
)


def _build_contents(
    system_prompt: str,
    history: list[dict],
    user_message: str,
) -> list[dict]:
    """
    Converts our flat history format into Gemini's 'contents' format.
    Gemini uses role: 'user' | 'model' (not 'assistant').
    The system prompt is injected as the first user turn + model ack.
    """
    contents = []

    # Inject system context as a priming exchange
    contents.append(
        {
            "role": "user",
            "parts": [{"text": f"[System instructions]\n{system_prompt}"}],
        }
    )
    contents.append(
        {
            "role": "model",
            "parts": [{"text": "Understood. I will follow these instructions."}],
        }
    )

    # Add conversation history (last 8 turns to stay within token budget)
    for turn in history[-8:]:
        role = "model" if turn["role"] == "assistant" else "user"
        contents.append(
            {
                "role": role,
                "parts": [{"text": turn["content"]}],
            }
        )

    # Add the current user message
    contents.append(
        {
            "role": "user",
            "parts": [{"text": user_message}],
        }
    )

    return contents


async def ask_gemini(
    system_prompt: str,
    history: list[dict],
    user_message: str,
) -> str:
    """
    Sends a request to Gemini and returns the generated text.
    Raises an exception on API error.
    """
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is not set.")

    payload = {
        "contents": _build_contents(system_prompt, history, user_message),
        "generationConfig": {
            "maxOutputTokens": 512,
            "temperature": 0.7,
            "topP": 0.9,
        },
    }

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            GEMINI_API_URL,
            params={"key": api_key},
            json=payload,
        )
        response.raise_for_status()
        data = response.json()

    # Extract the generated text from Gemini's response structure
    return data["candidates"][0]["content"]["parts"][0]["text"]
