from config import APP_REGISTRY
import subprocess


class Desktop:

    def open_application(self, application: str) -> None:

        try:
            app: str = APP_REGISTRY.get(application.lower(), application)
            
            subprocess.Popen(app)
            
            print(f"Opening {application}...")

        except FileNotFoundError:
            print(f"Application '{application}' not found.")

        except Exception as e:
            print(e)
