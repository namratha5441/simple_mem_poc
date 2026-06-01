from app.vlm.qwen_backend import (
    QwenBackend
)

# from app.vlm.gemma_backend import (
#     GemmaBackend
# )

def get_vlm(
    model_name="qwen"
):

    if model_name == "qwen":
        return QwenBackend()

    elif model_name == "gemma":
        return GemmaBackend()

    else:
        raise ValueError(
            f"Unknown model: {model_name}"
        )