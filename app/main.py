import os

os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

from app.vlm.inference import analyze_image

# from app.vlm.factory import (
#     get_vlm
# )

from app.observations.extractor import (
    extract_json
)

from app.observations.schema import (
    validate_observation
)

from app.memory.embedder import (
    ImageEmbedder,
    print_embedding_summary
)

from app.memory.store import (
    MemoryStore
)

from app.memory.summarizer import (
    summarize_memories
)

from app.memory.context_builder import (
    build_memory_context
)

from app.reasoning.task_generator import (
    generate_tasks,
    print_tasks
)

IMAGES = [
    "data/spill1.jpg",
    "data/clean_store.jpg",
    "data/spill2.jpg",
    "data/spill3.jpg"
]

embedder = ImageEmbedder()

memory_store = MemoryStore()

embedding_history = []

# vlm = get_vlm("gemma")
# vlm = get_vlm("qwen")

for image_path in IMAGES:

    print("\n" + "=" * 60)
    print(f"PROCESSING: {image_path}")
    print("=" * 60)

    # Step 1 — Embed image
    embedding = embedder.embed(
        image_path
    )

    print_embedding_summary(
        image_path,
        embedding,
        embedding_history
    )

    # Step 2 — Retrieve memories
    retrieved = memory_store.retrieve(
        embedding
    )

    # Step 3 — Build memory context
    memory_context = summarize_memories(
    retrieved
    )

    print("\n=== MEMORY CONTEXT ===")
    print(memory_context)

    # Step 4 — Run inference
    raw_output = analyze_image(
        image_path,
        memory_context
    )

    print("\n=== RAW OUTPUT ===")
    print(raw_output)

    # Step 5 — Extract JSON
    observation_json = extract_json(
        raw_output
    )

    observation = validate_observation(
        observation_json
    )

    print("\n=== OBSERVATION ===")
    print(observation)

    # Step 6 — Generate tasks
    tasks = generate_tasks(
        observation,
        retrieved
    )

    print("\n=== TASKS ===")
    print_tasks(tasks)

    # Step 7 — Store memory
    memory_store.add(
        embedding,
        observation,
        tasks
    )

    embedding_history.append({
        "image_path": image_path,
        "embedding": embedding
    })
