from google import genai
from config import Config
from backend.logger import logger

class GeminiClient:

    def __init__(self):
        if not Config.GEMINI_API_KEY:
            raise ValueError("API Key not found. Check .env file.")

        self.client = genai.Client(api_key=Config.GEMINI_API_KEY)

    def generate_response(self, prompt):
        try:
            response = self.client.models.generate_content(
                model=Config.MODEL_NAME,
                contents=prompt,
                config={
                    "temperature": Config.TEMPERATURE,
                    "max_output_tokens": Config.MAX_OUTPUT_TOKENS
                }
            )

            logger.info("Gemini API call successful")
            return response.text

        except Exception as e:
            logger.error(f"Gemini API error: {e}")
            return "⚠️ Technical issue occurred. Please try again."