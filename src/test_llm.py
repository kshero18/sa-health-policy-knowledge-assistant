from pathlib import Path
import sys

print("Script started", flush=True)

try:
    from llama_cpp import Llama
    print("Imported llama_cpp successfully", flush=True)
except Exception as e:
    print("Failed to import llama_cpp:", e, flush=True)
    sys.exit(1)

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "model.gguf"

print(f"Looking for model at: {MODEL_PATH}", flush=True)
print(f"Model exists: {MODEL_PATH.exists()}", flush=True)

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model not found at {MODEL_PATH}. "
        "Download a GGUF model and rename it to model.gguf."
    )

print("Loading model now...", flush=True)

llm = Llama(
    model_path=str(MODEL_PATH),
    n_ctx=1024,
    n_gpu_layers=0,
    verbose=False,
)

print("Model loaded successfully", flush=True)

response = llm.create_chat_completion(
    messages=[
        {
            "role": "system",
            "content": "You are helpful and concise.",
        },
        {
            "role": "user",
            "content": "Say hello in one sentence.",
        },
    ],
    max_tokens=80,
    temperature=0.1,
)

print("Response received:", flush=True)
print(response["choices"][0]["message"]["content"], flush=True)