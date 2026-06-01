def build_memory_context(memories):

    context = ""

    for mem in memories:

        context += f"""
Previous Observation:
{mem["observation"]}

Previous Tasks:
{mem["tasks"]}
"""

    return context