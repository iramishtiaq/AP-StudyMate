from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()


class LLMService:

    @staticmethod
    def get_llm():

        return ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0
        )