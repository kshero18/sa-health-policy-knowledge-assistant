from pathlib import Path
from llama_cpp import Llama


BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "model.gguf"


def load_llm() -> Llama:
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model not found at {MODEL_PATH}. "
            "Place your GGUF model at models/model.gguf"
        )

    print(f"Loading local LLM from: {MODEL_PATH}")

    llm = Llama(
        model_path=str(MODEL_PATH),
        n_ctx=2048,
        n_gpu_layers=0,
        chat_format="chatml",
        verbose=False,
    )

    return llm


def generate_answer(llm: Llama, system_prompt: str, user_prompt: str, max_tokens: int = 300) -> str:
    response = llm.create_chat_completion(
        messages=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ],
        max_tokens=max_tokens,
        temperature=0.0,
        top_p=0.8,
        repeat_penalty=1.15,
    )

    return response["choices"][0]["message"]["content"].strip()