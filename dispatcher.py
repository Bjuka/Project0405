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
            
            data = json.loads(response)
        except json.JSONDecodeError:
            print("Invalid JSON")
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
