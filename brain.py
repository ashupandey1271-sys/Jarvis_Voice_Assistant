import requests
import config


def ask_ai(prompt: str) -> str:
    """Send prompt to DeepSeek API and return the reply text."""
    if not config.DEEPSEEK_API_KEY:
        return "AI brain is not connected. Please add your API key in the .env file."

    headers = {
        "Authorization": f"Bearer {config.DEEPSEEK_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "You are Jarvis, a concise helpful voice assistant."},
            {"role": "user", "content": prompt},
        ],
    }

    try:
        response = requests.post(config.DEEPSEEK_URL, headers=headers, json=payload, timeout=15)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except requests.exceptions.RequestException as e:
        return f"Sorry, I couldn't reach the AI service. Error: {e}"
