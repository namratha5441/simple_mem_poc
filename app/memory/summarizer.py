def summarize_memories(memories):

    lines = []

    for mem in memories:

        observation = mem["observation"]

        issues = observation.get(
            "issues",
            []
        )

        for issue in issues:

            lines.append(
                f"Past issue: "
                f"{issue['issue_type']} "
                f"(severity={issue['severity']})"
            )

    return "\n".join(lines)