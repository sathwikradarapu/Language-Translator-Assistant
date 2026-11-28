from dotenv import load_dotenv
load_dotenv()
import os
GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")

from google import genai
client = genai.Client(api_key="GEMINI_API_KEY")

def language_translator(user_prompt):
    response = client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=user_prompt
    )
    return response


user_prompt = "Translate 'Good morning, how are you?' into French."
output = language_translator(user_prompt)
print(output.text)