import openai

openai.api_key = "YOUR_OPENAI_KEY"

def generate_script(topic):
    prompt = f"""
    Write a short Hindi YouTube Shorts script on: {topic}
    Make it emotional, spiritual, and engaging.
    Keep it under 100 words.
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['choices'][0]['message']['content']