import os
import tiktoken

from openai import OpenAI
from dotenv import load_dotenv

from instructions.general import GENERAL_INSTRUCTIONS
from prompts.summarizer import SUMMARIZER_PROMPT, build_summary_prompt


load_dotenv()

class AIService:
    def __init__(self):
        api_key = os.getenv("API_KEY")

        self.client = OpenAI(api_key=api_key)
        self.model = os.getenv("MODEL_NAME")


    def get_response(self, prompt):
        answer = self.client.responses.create(model=self.model,instructions=GENERAL_INSTRUCTIONS, input=prompt)

        return answer.output_text


    def summarize(self, text):
        prompt = build_summary_prompt(text)
        answer = self.client.responses.create(model=self.model,instructions=GENERAL_INSTRUCTIONS, input=prompt)

        return answer.output_text