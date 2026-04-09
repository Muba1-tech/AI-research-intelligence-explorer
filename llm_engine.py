import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

def summarize(text):
    """Summarize a research paper using Ollama."""
    try:
        prompt = f"Summarize this research paper in simple terms:\n{text[:2000]}"

        response = requests.post(OLLAMA_URL, json={
            "model": "deepseek-coder:6.7b",
            "prompt": prompt,
            "stream": True
        }, timeout=180, stream=True)

        response.raise_for_status()
        for line in response.iter_lines():
            if line:
                yield json.loads(line).get("response", "")
    except requests.exceptions.ConnectionError:
        yield "Error: Could not connect to Ollama. Make sure it's running on localhost:11434"
    except requests.exceptions.Timeout:
        yield "Error: Request timed out. The model is taking too long to respond."
    except Exception as e:
        yield f"Error: {str(e)}"
