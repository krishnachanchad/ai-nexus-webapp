import requests
import urllib.parse

def generate_poem(emotion, form, topic):
    # Construct a highly specific prompt to get the right output
    prompt = f"Write a {form} poem about {topic}. The emotion and tone of the poem must be deeply {emotion}. Do not include introductory text, just output the beautiful poem itself."
    
    encoded_prompt = urllib.parse.quote(prompt)
    url = f"https://text.pollinations.ai/{encoded_prompt}"
    
    try:
        response = requests.get(url, timeout=15)
        if response.status_code == 200:
            return response.text.strip()
        else:
            return generate_fallback_poem(emotion, form, topic)
    except Exception as e:
        return generate_fallback_poem(emotion, form, topic)

def generate_fallback_poem(emotion, form, topic):
    # Basic fallback in case of API issues
    return f"""The {topic} stands so still,
A silent voice upon the hill.
With {emotion} heart and weary eye,
We watch the moments passing by.

Though forms of {form} may try to bind,
The endless echoes of the mind.
A simple truth remains clear,
The {topic} is always near."""
