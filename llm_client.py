"""
EcoPantry AI - Multi-Tier LLM Client
Connects to:
  Tier 1: Course Endpoint (gpt-6-luna @ aiki-labs)
  Tier 2: Google Gemini API (Substitute / Live Fallback)
  Tier 3: Smart Deterministic Recipe Engine (Zero-Key Offline)
"""
import json
import requests

# ==========================================
# 1. Course Endpoint Configuration
# ==========================================
COURSE_API_KEY = "sk-cal-4ab4d3034d58994974f50c4a19ff8ce240a2a4d538af5868"
COURSE_BASE_URL = "https://aiki-labs.up.railway.app/api/v1"
COURSE_MODEL = "gpt-6-luna"

# ==========================================
# 2. Google Gemini API Configuration (Substitute)
# ==========================================
GEMINI_API_KEY = "AQ.Ab8RN6Kc9wO-bmcIyzW3PzsaSGqWq0rGFFcecZjniUa9HtCy_A"
GEMINI_KEY_NAME = "Gemini API Key 2"
GEMINI_PROJECT_NAME = "projects/782436405914"
GEMINI_PROJECT_NUMBER = "782436405914"
GEMINI_PRIMARY_MODEL = "gemini-3.5-flash-lite"
GEMINI_FALLBACK_MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-flash-latest",
    "gemini-3.1-flash-lite"
]


def get_openai_client(api_key: str = None):
    """Attempts to load the OpenAI official client if installed."""
    key = api_key if (api_key and api_key.strip()) else COURSE_API_KEY
    try:
        from openai import OpenAI
        return OpenAI(
            api_key=key,
            base_url=COURSE_BASE_URL
        )
    except ImportError:
        return None


def call_gemini_api(
    messages: list,
    system_prompt: str = None,
    max_tokens: int = 1500,
    api_key: str = None,
    model: str = None
) -> str:
    """
    Sends chat completion request to Google Gemini API using direct REST.
    Automatically handles message framing, system instructions, and multi-model failover.
    """
    active_key = api_key if (api_key and api_key.strip()) else GEMINI_API_KEY
    if not active_key:
        raise ValueError("Google Gemini API key is missing.")

    # Convert conversation history to Gemini contents structure
    contents = []
    for m in messages:
        role = "user" if m.get("role") in ["user", "system"] else "model"
        text = m.get("content", "")
        if text:
            contents.append({"role": role, "parts": [{"text": text}]})

    if not contents:
        contents = [{"role": "user", "parts": [{"text": "Hello"}]}]

    payload = {
        "contents": contents,
        "generationConfig": {
            "maxOutputTokens": min(max_tokens, 2048),
            "temperature": 0.7
        }
    }
    if system_prompt:
        payload["systemInstruction"] = {
            "parts": [{"text": system_prompt}]
        }

    models_to_try = [model] if model else GEMINI_FALLBACK_MODELS
    last_err = None

    for candidate in models_to_try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{candidate}:generateContent?key={active_key}"
        try:
            res = requests.post(
                url,
                headers={"Content-Type": "application/json"},
                json=payload,
                timeout=20
            )
            if res.status_code == 200:
                data = res.json()
                candidates = data.get("candidates", [])
                if candidates and "content" in candidates[0]:
                    parts = candidates[0]["content"].get("parts", [])
                    if parts and "text" in parts[0]:
                        return parts[0]["text"]
                raise RuntimeError(f"Unexpected response structure from Gemini ({candidate}): {res.text[:200]}")
            else:
                last_err = f"Model {candidate} HTTP {res.status_code}: {res.text[:200]}"
                continue
        except Exception as e:
            last_err = f"Model {candidate} exception: {str(e)}"
            continue

    raise RuntimeError(f"All Gemini models failed. Last error: {last_err}")


def call_course_llm(
    messages: list,
    system_prompt: str = None,
    max_tokens: int = 1500,
    api_key: str = None,
    fallback_to_gemini: bool = True
) -> str:
    """
    Sends chat completion request to the course endpoint.
    Uses openai SDK if available; otherwise falls back to direct REST API via requests.
    If the course endpoint fails (e.g. expired key, 502, out of tokens),
    automatically routes to Google Gemini API as live substitute.
    """
    active_key = api_key if (api_key and api_key.strip()) else COURSE_API_KEY

    # Prepare message list with system prompt
    formatted_messages = []
    if system_prompt:
        formatted_messages.append({"role": "system", "content": system_prompt})
    
    for m in messages:
        formatted_messages.append({"role": m["role"], "content": m["content"]})

    course_err = None

    # Strategy 1: Use official OpenAI SDK if installed
    client = get_openai_client(active_key)
    if client is not None:
        try:
            response = client.chat.completions.create(
                model=COURSE_MODEL,
                messages=formatted_messages,
                max_completion_tokens=min(max_tokens, 750),
                timeout=15.0
            )
            return response.choices[0].message.content
        except Exception as e:
            course_err = f"OpenAI SDK call failed: {str(e)}"

    # Strategy 2: Direct HTTP POST via requests
    if course_err is None:
        url = f"{COURSE_BASE_URL.rstrip('/')}/chat/completions"
        headers = {
            "Authorization": f"Bearer {active_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": COURSE_MODEL,
            "messages": formatted_messages,
            "max_completion_tokens": min(max_tokens, 750)
        }

        try:
            res = requests.post(url, headers=headers, json=payload, timeout=20)
            res.raise_for_status()
            data = res.json()
            return data["choices"][0]["message"]["content"]
        except Exception as e:
            course_err = f"Direct REST API call to course endpoint failed: {str(e)}"

    # Strategy 3: Automatic fallback to Google Gemini API
    if fallback_to_gemini:
        try:
            gemini_response = call_gemini_api(
                messages=messages,
                system_prompt=system_prompt,
                max_tokens=max_tokens
            )
            return gemini_response
        except Exception as gemini_err:
            raise RuntimeError(
                f"Course endpoint failed ({course_err}) and Gemini fallback failed ({str(gemini_err)})"
            )

    raise RuntimeError(course_err)
