from desktop import Desktop
from browser import Browser
from vision import Vision
from memory import Memory

import json
import re


class Dispatcher:

    def __init__(self):
        self.desktop = Desktop()
        self.browser = Browser(self.desktop)
        self.vision = Vision()
        self.memory = Memory()

    def validate(self, data) -> bool:
        """Validate the Brain's JSON response."""

        if isinstance(data, list):
            return True

        if not isinstance(data, dict):
            print("Invalid response: root must be a JSON object.")
            return False

        if "module" not in data:
            print("Invalid response: missing 'module' field.")
            return False

        if not isinstance(data["module"], str):
            print("Invalid response: 'module' must be a string.")
            return False

        if data["module"] == "chat":
            if not isinstance(data.get("message"), str):
                print("Invalid chat response: 'message' must be a string.")
                return False

        return True

    def dispatch(self, response: str) -> None:

        response = response.strip()

        if response.startswith("```json"):
            response = response[7:]

        if response.startswith("```"):
            response = response[3:]

        if response.endswith("```"):
            response = response[:-3]

        response = response.strip()

        print(response)

        try:
            data = json.loads(response)
        except json.JSONDecodeError:
            print("Brain returned invalid JSON.")
            return

        if not self.validate(data):
            return

        if isinstance(data, list):
            for item in data:
                self.dispatch(json.dumps(item))
            return

        module = data.get("module")

        # ==========================
        # CHAT
        # ==========================

        if module == "chat":

            message = re.sub(r"```[a-zA-Z]*", "", data["message"])
            message = message.replace("```", "")
            print(message.strip())

        # ==========================
        # DESKTOP
        # ==========================

        elif module == "desktop":

            action = data.get("action")

            if action == "open_application":

                application = data.get("application")

                if not isinstance(application, str):
                    print("Invalid application name")
                    return

                self.desktop.open_application(application)

            elif action == "type_text":

                text = data.get("text")

                if not isinstance(text, str):
                    print("Invalid text")
                    return

                self.desktop.type_text(text)

            elif action == "press_keys":

                keys = data.get("keys")

                if not isinstance(keys, list) or not all(isinstance(k, str) for k in keys):
                    print("Invalid keys")
                    return

                self.desktop.press_keys(keys)

            elif action == "close_application":

                application = data.get("application")

                if not isinstance(application, str):
                    print("Invalid application name")
                    return

                self.desktop.close_application(application)

            elif action in ("click", "double_click", "right_click", "move_mouse"):

                if "x" in data and "y" in data:

                    x = data["x"]
                    y = data["y"]

                elif "target" in data:

                    location = self.vision.locate(data["target"])

                    if not location:
                        print(f"Could not locate '{data['target']}'.")
                        return

                    x = location["x"]
                    y = location["y"]

                else:
                    print("Missing coordinates or target.")
                    return

                if action == "click":
                    self.desktop.click(x, y)

                elif action == "double_click":
                    self.desktop.double_click(x, y)

                elif action == "right_click":
                    self.desktop.right_click(x, y)

                elif action == "move_mouse":
                    self.desktop.move_mouse(x, y)

            else:
                print("Unknown desktop action")

        # ==========================
        # BROWSER
        # ==========================

        elif module == "browser":

            action = data.get("action")

            if action == "open_url":

                url = data.get("url")

                if not isinstance(url, str):
                    print("Invalid URL")
                    return

                self.browser.open_url(url)

            elif action == "search":

                query = data.get("query")

                if not isinstance(query, str):
                    print("Invalid query")
                    return

                self.browser.search(query)

            elif action == "new_tab":
                self.browser.new_tab()

            elif action == "close_tab":
                self.browser.close_tab()

            elif action == "refresh":
                self.browser.refresh()

            elif action == "back":
                self.browser.back()

            elif action == "forward":
                self.browser.forward()

            else:
                print("Unknown browser action")

        # ==========================
        # VISION
        # ==========================

        elif module == "vision":

            action = data.get("action")

            if action == "take_screenshot":

                self.vision.take_screenshot()

            elif action == "analyze_screen":

                prompt = data.get("prompt")

                if not isinstance(prompt, str):
                    print("Invalid prompt")
                    return

                result = self.vision.analyze_screen(prompt)
                print(result)

            elif action == "locate":

                target = data.get("target")

                if not isinstance(target, str):
                    print("Invalid target")
                    return

                print(self.vision.locate(target))

            elif action == "locate_and_click":

                target = data.get("target")

                if not isinstance(target, str):
                    print("Invalid target")
                    return

                location = self.vision.locate(target)

                if location:
                    self.desktop.click(location["x"], location["y"])
                else:
                    print(f"Could not locate '{target}'.")

            else:
                print("Unknown vision action")

        # ==========================
        # MEMORY
        # ==========================

        elif module == "memory":

            action = data.get("action")

            if action == "remember":

                key = data.get("key")
                value = data.get("value")

                if not isinstance(key, str):
                    print("Invalid memory key")
                    return

                result = self.memory.remember(key, value)
                print(result)

            elif action == "recall":

                key = data.get("key")

                if not isinstance(key, str):
                    print("Invalid memory key")
                    return

                result = self.memory.recall(key)
                if result["status"] == "success":
                    print(result["value"])
                else:
                    print(result["message"])

            elif action == "forget":

                key = data.get("key")

                if not isinstance(key, str):
                    print("Invalid memory key")
                    return

                result = self.memory.forget(key)
                print(result)

            elif action == "list":

                result = self.memory.list_memories()
                print(result)

            elif action == "clear":

                result = self.memory.clear()
                print(result)

            else:
                print("Unknown memory action")

        # ==========================
        # ERROR
        # ==========================

        elif module == "error":

            print(data["message"])

        else:

            print(f"Unknown module: {module}")