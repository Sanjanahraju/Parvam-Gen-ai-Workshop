import os
import sys
import requests

# If you want, you can set GEMINI_API_KEY in your environment instead of hardcoding.
API_KEY = os.getenv("GEMINI_API_KEY", "AQ.Ab8RN6K5N4K8WSj4213614RcYNm8tRx87W8PX1xGWAylPRqLaw")

# Default Gemini endpoint for Google Generative Language API.
GEMINI_ENDPOINT = os.getenv(
    "GEMINI_ENDPOINT",
    "https://generativelanguage.googleapis.com/v1beta2/models/gemini-1.0:generateText",
)

# Use "apikey" if the key is a Google API key, or "bearer" if you already have a bearer token.
AUTH_TYPE = os.getenv("GEMINI_AUTH_TYPE", "apikey").lower()


def build_headers() -> dict:
    headers = {"Content-Type": "application/json"}
    if AUTH_TYPE == "bearer":
        headers["Authorization"] = f"Bearer {API_KEY}"
    return headers


def build_url() -> str:
    if AUTH_TYPE == "apikey":
        return f"{GEMINI_ENDPOINT}?key={API_KEY}"
    return GEMINI_ENDPOINT


def ask_gemini(question: str) -> str:
    url = build_url()
    payload = {
        "prompt": {"text": question},
        "temperature": 0.7,
        "maxOutputTokens": 512,
    }

    response = requests.post(url, headers=build_headers(), json=payload, timeout=30)
    response.raise_for_status()
    data = response.json()

    # The Gemini API returns generated text inside candidates[0].content for the v1beta2 endpoint.
    if "candidates" in data and isinstance(data["candidates"], list) and data["candidates"]:
        return data["candidates"][0].get("content", "")

    return data.get("output", {}).get("text", "") or str(data)


def main() -> None:
    print("Gemini chatbot (type 'exit' or 'quit' to stop)")
    print("Press Enter after each question.")

    while True:
        try:
            question = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye.")
            break

        if not question:
            continue
        if question.lower() in {"exit", "quit", "bye"}:
            print("Goodbye.")
            break

        try:
            answer = ask_gemini(question)
            print("Gemini:", answer.strip())
        except requests.HTTPError as error:
            print("Error calling Gemini API:", error)
            if error.response is not None:
                print(error.response.text)
        except Exception as error:
            print("Unexpected error:", error)


if __name__ == "__main__":
    if not API_KEY:
        print("Missing Gemini API key. Set GEMINI_API_KEY or hardcode API_KEY.")
        sys.exit(1)
    main()
