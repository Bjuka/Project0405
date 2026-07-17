import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent


def run(command):
    """Run a command and stop if it fails."""
    print(f"\n>> {' '.join(command)}")
    result = subprocess.run(command)
    if result.returncode != 0:
        print("\nInstallation failed.")
        sys.exit(result.returncode)


def ollama_exists():
    try:
        subprocess.run(
            ["ollama", "--version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True,
        )
        return True
    except (FileNotFoundError, subprocess.CalledProcessError):
        return False


def ollama_model_exists(model_name):
    try:
        result = subprocess.run(
            ["ollama", "list"],
            capture_output=True,
            text=True,
            check=True,
        )
        return model_name in result.stdout
    except Exception:
        return False


print("=" * 60)
print("          Project0405 Installer")
print("=" * 60)

# Upgrade pip
print("\nUpgrading pip...")
run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])

# Install Python packages
print("\nInstalling Python packages...")
run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

# Create folders
print("\nCreating project folders...")

(PROJECT_ROOT / "logs").mkdir(exist_ok=True)
(PROJECT_ROOT / "data").mkdir(exist_ok=True)
(PROJECT_ROOT / "Goclick").mkdir(exist_ok=True)

# Create memory.json
memory = PROJECT_ROOT / "memory.json"

if not memory.exists():
    memory.write_text("{}")
    print("✓ Created memory.json")
else:
    print("✓ memory.json already exists")

# -------------------------------------------------------
# GoClick Download (ADD LATER)
# -------------------------------------------------------
#
# After uploading your GoClick model to Hugging Face,
# uncomment the code below and replace YOUR_USERNAME.
#
# from huggingface_hub import snapshot_download
#
# print("\nDownloading GoClick model...")
#
# snapshot_download(
#     repo_id="YOUR_USERNAME/GoClick-Base",
#     local_dir="Goclick/GoClick-Base",
#     local_dir_use_symlinks=False,
# )
#
# -------------------------------------------------------

# Ollama setup
print("\nChecking Ollama...")

if not ollama_exists():
    print("✗ Ollama is not installed.")
    print("Install Ollama first, then run install.py again.")
else:
    print("✓ Ollama detected")

    MODELS = [
        "qwen2.5-coder:7b",
        "qwen2.5vl:7b",
    ]

    for model in MODELS:
        if ollama_model_exists(model):
            print(f"✓ {model} already installed")
        else:
            print(f"\nDownloading {model}...")
            run(["ollama", "pull", model])

print("\n" + "=" * 60)
print("Project0405 setup completed successfully!")
print("=" * 60)
print("\nNext step:")
print("    python main.py")
print("\nHappy Coding!")