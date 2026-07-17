import torch
from transformers import AutoProcessor, AutoModelForCausalLM

MODEL_PATH = r"C:\Project0405\GoClick\GoClick-Base"

print("PyTorch:", torch.__version__)
print("CUDA Available:", torch.cuda.is_available())

print("Loading processor...")
processor = AutoProcessor.from_pretrained(
    MODEL_PATH,
    trust_remote_code=True
)

print("Loading model...")
model = AutoModelForCausalLM.from_pretrained(
    MODEL_PATH,
    trust_remote_code=True,
    torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
)

if torch.cuda.is_available():
    model = model.cuda()

model.eval()

print("\nModel loaded successfully!")
print("Device:", next(model.parameters()).device)