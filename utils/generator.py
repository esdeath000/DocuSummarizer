import requests
from dotenv import load_dotenv
import os

load_dotenv()

length_map = {
    "small": "1-2 sentences",
    "medium": "3-5 sentences",
    "large": "5+ sentences"
}

def generate_response(text: str, summary_length: str):
    """
    Generate a summary response using the API.
    """
    __API_KEY = os.getenv("GEMINI_API_KEY")
    if not __API_KEY:
        return {"error": "❌ GEMINI_API_KEY not found. Please set it in your .env file."}

    try:
        response = requests.post(
            "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent",
            headers={
                "Content-Type": "application/json",
                "X-goog-api-key": __API_KEY,
            },
            json={
                "contents": [
                    {
                        "parts": [
                            {
                                "text": f"Summarize this into a {summary_length} summary ({length_map[summary_length]}):\n{text}"
                            }
                        ]
                    }
                ]
            },
            timeout=60,
        )

        data = response.json()

        if response.status_code != 200:
            return {"error": f"API Error {response.status_code}: {data}"}

        generated_text = data["candidates"][0]["content"]["parts"][0]["text"]
        return {"generated_text": generated_text}

    except Exception as e:
        return {"error": str(e)}
