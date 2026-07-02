import pyautogui
import ollama
from config import OLLAMA_HOST, VISION_MODEL


class Vision:

    def __init__(self):
        self.client = ollama.Client(host=OLLAMA_HOST)

    def take_screenshot(self, path: str = "screen.png") -> str:

        screenshot = pyautogui.screenshot()

        screenshot.save(path)

        return path

    def analyze_screen(self, prompt: str) -> str:

        path = self.take_screenshot()

        response = self.client.chat(
            model=VISION_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                    "images": [path],
                }
            ],
        )

        return response["message"]["content"]

    def locate(self, target: str):
    
        print(f"Looking for: {target}")