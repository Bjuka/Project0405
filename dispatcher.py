from desktop import Desktop
from browser import Browser
from vision import Vision
import json


class Dispatcher:

    def __init__(self):
        self.desktop = Desktop()
        self.browser = Browser(self.desktop)
        self.vision = Vision()

    def dispatch(self, response: str) -> None:

        try:
            response = response.strip()
            
            if response.startswith("```json"):
                response = response[7:]
            
            if response.startswith("```"):
                response = response[3:]
            
            if response.endswith("```"):
                response = response[:-3]
            
            response = response.strip()

            print(response)        #prints the raw module response
            
            data = json.loads(response)
        except json.JSONDecodeError:
            print("Invalid JSON")
            return

        if isinstance(data, list):
            for item in data:
                self.dispatch(json.dumps(item))
            return

        
        module = data.get("module")

        if module == "chat":
            print(data["message"])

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

            else:
                print("Unknown desktop action")

            
        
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
        
            else:
                print("Unknown vision action")

        elif module == "memory":
            print("Memory action:")
            print(data)

        elif module == "error":
            print(data["message"])

        else:
            print("Unknown module")
