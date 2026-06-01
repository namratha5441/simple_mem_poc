from transformers import (
    AutoProcessor,
    AutoModelForImageTextToText
)

from PIL import Image

from app.prompts.prompt_builder import (
    build_prompt
)

MODEL_NAME = (
    "google/gemma-3-4b-it"
)

processor = AutoProcessor.from_pretrained(
    MODEL_NAME
)

model = (
    AutoModelForImageTextToText
    .from_pretrained(
        MODEL_NAME,
        device_map="cpu"
    )
)

class GemmaBackend:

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
                        "type": "image"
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
            add_generation_prompt=True,
            tokenize=False
        )

        inputs = processor(
            text=text,
            images=image,
            return_tensors="pt"
        )

        generated_ids = model.generate(
            **inputs,
            max_new_tokens=256,
            do_sample=False
        )

        output = processor.decode(
            generated_ids[0],
            skip_special_tokens=True
        )

        return output