import json
import re


def extract_json(raw_text):

    cleaned = raw_text.strip()

    cleaned = cleaned.replace(
        "```json",
        ""
    )

    cleaned = cleaned.replace(
        "```",
        ""
    )

    cleaned = re.sub(
        r"<\|.*?\|>",
        "",
        cleaned
    )

    start = cleaned.find("{")

    if start == -1:
        raise ValueError(
            "No JSON object found"
        )

    brace_count = 0
    end = None

    for i in range(start, len(cleaned)):

        if cleaned[i] == "{":
            brace_count += 1

        elif cleaned[i] == "}":
            brace_count -= 1

            if brace_count == 0:
                end = i + 1
                break

    json_text = cleaned[start:end]

    return json.loads(json_text)