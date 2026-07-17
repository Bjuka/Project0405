# Project0405

DEDICATED TO MA MADAM 🌻🌻
A local AI assistant capable of desktop automation, browser automation, computer vision, and code generation while running primarily on local models.

---

## Features

- 🤖 Local AI Assistant (Ollama)
- 🖥 Desktop Automation
- 🌐 Browser Automation
- 👁 Computer Vision (GoClick)
- 🧠 Local Memory
- 💻 Code Generation
- 🔒 Offline Support

---

## Tech Stack

- Python 3.13+
- Ollama
- Transformers
- PyTorch
- Hugging Face
- OpenCV
- PyAutoGUI

---

## Requirements

- Python 3.10 or newer (3.13 recommended)
- Ollama installed and added to PATH
- CUDA 12.8 (optional, for NVIDIA GPU acceleration)

---

Right now, the GoClick model is on kaggle.con due to issues with login in huggingface. I will migrate it to huggingface when i can. Until then follow these instructions to download it:

Link : [Goclick-Base](https://www.kaggle.com/datasets/teddbans/goclick-base)

## Downloading GoClick Model

The GoClick model is not included in this repository because it exceeds GitHub's file size limit.

### 1. Install the Kaggle API

```bash
pip install kaggle
```

### 2. Create a Kaggle API Token

1. Go to https://www.kaggle.com/settings
2. Scroll to **API**
3. Click **Create New Token**
4. A file named `kaggle.json` will be downloaded.

### 3. Place the API Token

#### Windows

Copy `kaggle.json` to:

```text
C:\Users\<YOUR_USERNAME>\.kaggle\
```

#### Linux / macOS

```text
~/.kaggle/
```

### 4. Download the GoClick Model

```bash
kaggle datasets download -d /teddbans/goclick-base
```

### 5. Extract the ZIP

Extract the downloaded ZIP so your project structure becomes:

```text
Project0405/
│
├── Goclick/
│   └── GoClick-Base/
│       ├── config.json
│       ├── model.safetensors
│       ├── tokenizer.json
│       ├── generation_config.json
│       └── ...
```

### 6. Run Project0405

```bash
python main.py
```

---
## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Project0405.git
cd Project0405
```

Create a virtual environment:

```bash
python -m venv automation-env
```

Activate it:

### Windows

```bash
automation-env\Scripts\activate
```

### Linux / macOS

```bash
source automation-env/bin/activate
```

Run the installer:

```bash
python install.py
```

or manually:

```bash
pip install -r requirements.txt
```

---

## Ollama Models

Project0405 currently uses:

```text
qwen2.5-coder:7b
qwen2.5vl:7b
```

If they aren't already installed:

```bash
ollama pull qwen2.5-coder:7b
ollama pull qwen2.5vl:7b
```

---

## GoClick

GoClick is required for computer vision.

Download the GoClick model and place it in:

```text
Project0405/
└── Goclick/
    └── GoClick-Base/
```

After downloading, the folder should contain files such as:

```text
config.json
model.safetensors
generation_config.json
tokenizer.json
tokenizer_config.json
vocab.json
...
```

> **Note:** The GoClick model is intentionally not included in this repository because it exceeds GitHub's file size limits.

---

## Running

```bash
python main.py
```

---

## Current Modules

- Brain
- Dispatcher
- Desktop
- Browser
- Vision
- Memory

---

## Project Structure

```text
Project0405/
│
├── brain.py
├── browser.py
├── config.py
├── desktop.py
├── dispatcher.py
├── install.py
├── main.py
├── memory.py
├── vision.py
│
├── prompts/
├── tests/
│
├── requirements.txt
├── README.md
└── setup.bat
```

---

## License

This project is licensed under the MIT License.