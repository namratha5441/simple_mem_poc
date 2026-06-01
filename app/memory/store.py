import faiss
import numpy as np


class MemoryStore:

    def __init__(
        self,
        min_similarity=0.72
    ):

        self.memories = []

        self.index = faiss.IndexFlatIP(512)

        self.min_similarity = min_similarity

    def add(
        self,
        embedding,
        observation,
        tasks
    ):

        self.memories.append({
            "observation": observation,
            "tasks": tasks
        })

        self.index.add(
            np.array([embedding]).astype(
                "float32"
            )
        )

    def retrieve(
    self,
    embedding,
    top_k=3
   ):

        if len(self.memories) == 0:

            print("\n=== MEMORY RETRIEVAL ===")
            print("No memories yet.")

            return []

        D, I = self.index.search(
            np.array([embedding]).astype(
                "float32"
            ),
            top_k
        )

        print("\n=== MEMORY RETRIEVAL ===")

        retrieved_memories = []

        for idx, score in zip(I[0], D[0]):

            if idx == -1:
                continue

            if score < self.min_similarity:

                print(
                    f"Skipped memory {idx} "
                    f"(similarity={score:.4f}, "
                    f"below threshold={self.min_similarity:.2f})"
                )

                continue

            print(
                f"Retrieved memory {idx} "
                f"(similarity={score:.4f})"
            )

            if idx < len(self.memories):

                retrieved_memories.append(
                    self.memories[idx]
                )

        if not retrieved_memories:

            print("No relevant memories above similarity threshold.")

        return retrieved_memories
