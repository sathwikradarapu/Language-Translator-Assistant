from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def language_translator(user_prompt):
    response = client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=user_prompt
    )
    return response


user_prompt = "Translate 'Good morning, how are you?' into French."
output = language_translator(user_prompt)
print(output.text)