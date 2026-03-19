import requests

API_KEY = "YOUR_11LABS_KEY"

def generate_voice(text, filename):
    url = "https://api.elevenlabs.io/v1/text-to-speech/YOUR_VOICE_ID"

    headers = {
        "xi-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    data = {
        "text": text,
        "model_id": "eleven_multilingual_v2"
    }

    response = requests.post(url, json=data, headers=headers)

    with open(filename, "wb") as f:
        f.write(response.content)