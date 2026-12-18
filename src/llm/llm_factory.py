import os

from dotenv import load_dotenv

from src.llm.openai_client import OpenAIClient
from src.llm.gemini_client import GeminiClient

load_dotenv()


class LLMFactory:

    @staticmethod
    def get_client(provider):

        provider = provider.lower()

        if provider == "openai":

            return OpenAIClient(
                os.getenv("OPENAI_API_KEY")
            )

        elif provider == "gemini":

            return GeminiClient(
                os.getenv("GOOGLE_API_KEY")
            )

        raise ValueError(
            f"Provider {provider} not supported."
        )