def build_prompt(memory_context=""):

    previous_observations = (
        memory_context
        if memory_context.strip()
        else "No previous relevant observations."
    )

    return f"""
You are an operational inspection AI.

Analyze the current image carefully.

Your primary job is to report only operational issues that are
clearly visible in the current image.

You may use previous operational memories
only after identifying a visible issue in the current image.

If a visible issue in the current image is similar to previous memories,
mention recurrence patterns explicitly.

Previous memories must never cause you to invent an issue that is not
visible in the current image.

Previous related observations:
{previous_observations}

Return ONLY valid JSON.

Rules:
- No markdown
- No explanations
- Output must start with {{
- Output must end with }}
- If there are no clear operational issues, return "issues": []
- Do not report spills unless liquid or wet material is visibly present on the floor
- Do not report damaged_rack unless a rack or shelf is visibly broken, collapsed, tilted, or unsafe
- Do not treat normal boxes, displays, products, or clean aisles as operational issues

Allowed issue types:
- spill
- dirty_shelf
- blocked_aisle
- damaged_rack
- misplaced_items

Schema:
{{
  "scene_type": "",
  "objects": [],
  "issues": [
    {{
      "issue_type": "",
      "severity": "",
      "confidence": 0.0,
      "description": ""
    }}
  ]
}}
"""
