import torch
import cv2
from PIL import Image
from transformers import AutoProcessor, AutoModelForCausalLM

print("===================================")
print(" Qwen2.5-VL Vision Test (LOCAL FIXED)")
print("===================================")

# =========================
# Model ID
# =========================
model_id = "Qwen/Qwen2.5-VL-2B-Instruct"

# =========================
# Load Processor + Model
# =========================
print("[INFO] Loading model... (first time may take a while)")

processor = AutoProcessor.from_pretrained(
    model_id,
    trust_remote_code=True
)

model = AutoModelForCausalLM.from_pretrained(
    model_id,
    torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
    device_map="auto",
    trust_remote_code=True
)

print("[INFO] Model loaded successfully")

# =========================
# Camera Capture
# =========================
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("[ERROR] Camera not opened")
    exit()

ret, frame = cap.read()

if not ret:
    print("[ERROR] Frame capture failed")
    exit()

print("[INFO] Frame captured")

# =========================
# Convert image
# =========================
frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
image = Image.fromarray(frame_rgb)

# =========================
# Chat-style prompt
# =========================
messages = [
    {
        "role": "user",
        "content": [
            {"type": "image", "image": image},
            {"type": "text", "text": "Describe what you see in this image in detail."}
        ]
    }
]

# =========================
# Tokenize via chat template
# =========================
inputs = processor.apply_chat_template(
    messages,
    add_generation_prompt=True,
    return_tensors="pt"
).to(model.device)

# =========================
# Generate output
# =========================
print("[INFO] Running inference...")

output = model.generate(
    inputs,
    max_new_tokens=120
)

# Decode result
result = processor.decode(output[0], skip_special_tokens=True)

# =========================
# Output
# =========================
print("\n================ RESULT ================\n")
print(result)
print("\n========================================")

cap.release()

print("[INFO] Test completed")