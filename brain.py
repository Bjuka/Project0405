from pathlib import Path
import ollama
from config import OLLAMA_HOST, OLLAMA_MODEL

PROMPT_PATH = Path(__file__).parent / "prompts" / "system_prompt.txt"


class Brain:

    def __init__(self):
        self.client = ollama.Client(host=OLLAMA_HOST)

        with open(PROMPT_PATH, "r", encoding="utf-8") as f:
            self.system_prompt = f.read()

    def process(self, command: str) -> str:

        response = self.client.chat(
            model=OLLAMA_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": self.system_prompt
                },
                {
                    "role": "user",
                    "content": command
                }
            ]
        )

        return response["message"]["content"]
