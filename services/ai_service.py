# import os
# from openai import OpenAI
# import google.generativeai as genai
# from app.config import Config

# class AIService:
#     def __init__(self):
#         self.provider = Config.AI_PROVIDER
#         if self.provider == "openai":
#             self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
#         elif self.provider == "gemini":
#             genai.configure(api_key=Config.GEMINI_API_KEY)
#             self.model = genai.GenerativeModel('gemini-pro')

#     def generate_response(self, system_prompt: str, user_prompt: str) -> str:
#         """Pluggable AI generation supporting OpenAI and Gemini."""
#         if self.provider == "openai":
#             response = self.client.chat.completions.create(
#                 model="gpt-4-turbo",
#                 messages=[
#                     {"role": "system", "content": system_prompt},
#                     {"role": "user", "content": user_prompt}
#                 ],
#                 temperature=0.2
#             )
#             return response.choices[0].message.content
#         elif self.provider == "gemini":
#             prompt = f"{system_prompt}\n\n{user_prompt}"
#             response = self.model.generate_content(prompt)
#             return response.text
#         else:
#             raise ValueError(f"Unsupported AI provider: {self.provider}")
        
import os
from openai import OpenAI
from google import genai
from app.config import Config

class AIService:
    def __init__(self):
        self.provider = Config.AI_PROVIDER
        if self.provider == "openai":
            self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        elif self.provider == "gemini":
            # Updated to the new GenAI Client structure
            self.client = genai.Client(api_key=Config.GEMINI_API_KEY)

    def generate_response(self, system_prompt: str, user_prompt: str) -> str:
        """Pluggable AI generation supporting OpenAI and Gemini."""
        if self.provider == "openai":
            response = self.client.chat.completions.create(
                model="gpt-4-turbo",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.2
            )
            return response.choices[0].message.content
        elif self.provider == "gemini":
            # Updated to the new generation syntax and modern model
            prompt = f"{system_prompt}\n\n{user_prompt}"
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
            )
            return response.text
        else:
            raise ValueError(f"Unsupported AI provider: {self.provider}")