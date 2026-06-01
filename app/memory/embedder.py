import torch
import open_clip
import numpy as np

from PIL import Image


class ImageEmbedder:

    def __init__(self):

        self.model, _, self.preprocess = (
            open_clip.create_model_and_transforms(
                "ViT-B-32",
                pretrained="openai"
            )
        )

        self.model.eval()

    def embed(self, image_path):

        image = Image.open(image_path)

        image = self.preprocess(
            image
        ).unsqueeze(0)

        with torch.no_grad():

            emb = self.model.encode_image(
                image
            )

            emb /= emb.norm(
                dim=-1,
                keepdim=True
            )

        return emb.cpu().numpy()[0]


def print_embedding_summary(
    image_path,
    embedding,
    previous_embeddings=None,
    preview_size=8
):

    previous_embeddings = previous_embeddings or []

    preview = np.array2string(
        embedding[:preview_size],
        precision=4,
        separator=", "
    )

    print("\n=== IMAGE EMBEDDING ===")
    print(f"Image       : {image_path}")
    print(f"Dimensions  : {embedding.shape[0]}")
    print(f"Norm        : {np.linalg.norm(embedding):.4f}")
    print(f"Preview     : {preview}")

    if not previous_embeddings:

        print("Similarities: No previous embeddings yet.")
        return

    print("Similarities:")

    for previous in previous_embeddings:

        similarity = float(
            np.dot(
                embedding,
                previous["embedding"]
            )
        )

        print(
            f"- {previous['image_path']}: "
            f"{similarity:.4f}"
        )
