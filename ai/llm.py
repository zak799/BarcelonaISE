from pathlib import Path

from llama_cpp import Llama

from config import MODELS_DIR, MODEL_PATTERN

model_files = list(MODELS_DIR.rglob(MODEL_PATTERN))

if not model_files:
    raise FileNotFoundError("LLM not found.")


llm = Llama(
    model_path=str(model_files[0]),
    n_ctx=4096,
    n_threads=14,
    n_threads_batch=18,
    n_batch=512,
    n_gpu_layers=0,
    use_mmap=True,
    use_mlock=False,
    flash_attn=True,
    verbose=False,
)  # used crap model becuz of specs use larger params and better llama config.
