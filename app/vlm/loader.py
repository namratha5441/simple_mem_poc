from transformers import (
    AutoProcessor,
    Qwen2_5_VLForConditionalGeneration
)

import torch

MODEL_NAME = "Qwen/Qwen2.5-VL-3B-Instruct"

DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"

processor = AutoProcessor.from_pretrained(
    MODEL_NAME
)

model = Qwen2_5_VLForConditionalGeneration.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float16
)

model.to(DEVICE)

model.eval()