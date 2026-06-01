from transformers import (
    AutoProcessor,
    Qwen2_5_VLForConditionalGeneration
)

from PIL import Image

from app.prompts.prompt_builder import (
    build_prompt
)

MODEL_NAME = (
    "Qwen/Qwen2.5-VL-3B-Instruct"
)

processor = AutoProcessor.from_pretrained(
    MODEL_NAME
)

model = (
    Qwen2_5_VLForConditionalGeneration
    .from_pretrained(
        MODEL_NAME,
        device_map="cpu"
    )
)

class QwenBackend:

    def analyze(
        self,
        image_path,
        memory_context=""
    ):

        image = Image.open(
            image_path
        ).convert("RGB")

        prompt = build_prompt(
            memory_context
        )

        messages = [
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "image": image
                    },
                    {
                        "type": "text",
                        "text": prompt
                    }
                ]
            }
        ]

        text = processor.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True
        )

        inputs = processor(
            text=[text],
            images=[image],
            padding=True,
            return_tensors="pt"
        )

        generated_ids = model.generate(
            **inputs,
            max_new_tokens=256,
            do_sample=False
        )

        output = processor.batch_decode(
            generated_ids,
            skip_special_tokens=True
        )[0]

        return output