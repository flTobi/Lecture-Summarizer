import google.generativeai as genai
from abc import ABC, abstractmethod
from .utils import logger
import config

class LLMSummarizer(ABC):
    @abstractmethod
    def generate_summary(self, transcript_text, prompt_template):
        pass

class GeminiSummarizer(LLMSummarizer):
    def __init__(self, api_key):
        if not api_key:
            raise ValueError("Google API Key is missing. Set GOOGLE_API_KEY env var.")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(config.LLM_MODEL_NAME)

    def generate_summary(self, transcript_text, prompt_template):
        logger.info(f"🧠 Sending {len(transcript_text)} chars to Gemini...")
        
        full_prompt = f"{prompt_template}\n\nHere is the lecture transcript:\n\n{transcript_text}"
        
        try:
            response = self.model.generate_content(full_prompt)
            return response.text
        except Exception as e:
            logger.error(f"❌ Gemini Error: {e}")
            return None

# Add a new summarizer here, if needed
def get_summarizer():
    return GeminiSummarizer(config.GOOGLE_API_KEY)
