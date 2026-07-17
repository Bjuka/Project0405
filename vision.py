import re
import pyautogui
import ollama
import torch

from pathlib import Path
from transformers import AutoProcessor, AutoModelForCausalLM

from config import OLLAMA_HOST, VISION_MODEL

GOCLICK_MODEL = r"C:\Project0405\GoClick\GoClick-Base"

GROUNDING_PROMPT_PATH = Path(__file__).parent / "prompts" / "grounding_prompt.txt"


class Vision:

    def __init__(self):

        # --------------------------
        # Ollama (existing)
        # --------------------------

        self.client = ollama.Client(host=OLLAMA_HOST)

        with open(GROUNDING_PROMPT_PATH, "r", encoding="utf-8") as f:
            self.grounding_prompt = f.read().strip()

        # --------------------------
        # GoClick
        # --------------------------

        print("Loading GoClick...")

        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        self.processor = AutoProcessor.from_pretrained(
            GOCLICK_MODEL,
            trust_remote_code=True
        )

        self.model = AutoModelForCausalLM.from_pretrained(
            GOCLICK_MODEL,
            trust_remote_code=True,
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
        ).to(self.device)

        self.model.eval()

        print("GoClick Ready.")

    # ------------------------------------------------------------

    def take_screenshot(self, path="screen.png"):

        screenshot = pyautogui.screenshot()
        screenshot.save(path)

        return path

    # ------------------------------------------------------------

    def analyze_screen(self, prompt):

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

    # ------------------------------------------------------------

    def locate(self, target):

        image = pyautogui.screenshot()
        width, height = image.size  # Defined early so post_process can use it

        prompt = self.grounding_prompt.replace("<TARGET>", target)

        raw_inputs = self.processor(
            text=prompt,
            images=image,
            return_tensors="pt"
        )

        inputs = {}

        for k, v in raw_inputs.items():

            if torch.is_floating_point(v):
                v = v.to(
                    device=self.device,
                    dtype=self.model.dtype
                )
            else:
                v = v.to(self.device)

            inputs[k] = v

        # Debug: print tensor types
        for k, v in inputs.items():
            print(k, v.dtype, v.device)

        with torch.no_grad():

            generated_ids = self.model.generate(
                **inputs,
                max_new_tokens=64,
                do_sample=False
            )

        # Decode token IDs into text coordinates
        generated_text = self.processor.batch_decode(generated_ids, skip_special_tokens=False)[0]

        # Optional standard post processing path
        try:
            parsed = self.processor.post_process_generation(
                generated_text,
                task="<CAPTION_TO_PHRASE_GROUNDING>",
                image_size=(width, height),
            )
        except Exception as e:
            parsed = None
            print("[GoClick Parsed Error]", e)
        
        print("[GoClick Raw]", generated_text)
        print("[GoClick Parsed]", parsed)

        # Extract numeric bounding tags directly using regex
        loc_values = re.findall(r"<loc_(\d+)", generated_text)
        coords = [int(v) for v in loc_values]

        if len(coords) >= 4:

            x1, y1, x2, y2 = coords[:4]

            center_x = ((x1 + x2) / 2) / 1000.0 * width
            center_y = ((y1 + y2) / 2) / 1000.0 * height

            return {
                "x": int(center_x),
                "y": int(center_y),
            }

        elif len(coords) >= 2:

            x, y = coords[:2]

            return {
                "x": int((x / 1000.0) * width),
                "y": int((y / 1000.0) * height),
            }

        print("Unexpected GoClick output.")

        return {
            "x": 0,
            "y": 0,
        }