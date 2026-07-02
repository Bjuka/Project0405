OLLAMA_HOST = "http://127.0.0.1:11434"

BRAIN_MODEL = "qwen2.5-coder:7b"
VISION_MODEL = "qwen2.5vl:7b"


APP_REGISTRY: dict[str,str] = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "calc": "calc.exe",
    "command prompt": "cmd.exe",
    "cmd": "cmd.exe",
    "brave": r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
    "zed": r"C:\Users\aryan\AppData\Local\Programs\Zed\bin\Zed.exe",
}