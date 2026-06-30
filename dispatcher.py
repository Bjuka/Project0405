from desktop import Desktop
import json


class Dispatcher:

    def __init__(self):
        self.desktop = Desktop()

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

            print(response)
            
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
            print("Browser action:")
            print(data)

        elif module == "vision":
            print("Vision action:")
            print(data)

        elif module == "memory":
            print("Memory action:")
            print(data)

        elif module == "error":
            print(data["message"])

        else:
            print("Unknown module")
