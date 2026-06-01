IMMEDIATE_TASKS = {
    "spill": {
        "task": "Clean spill immediately",
        "priority": "critical"
    },
    "dirty_shelf": {
        "task": "Clean shelf area",
        "priority": "high"
    },
    "blocked_aisle": {
        "task": "Clear blocked aisle",
        "priority": "critical"
    },
    "damaged_rack": {
        "task": "Inspect and secure damaged rack",
        "priority": "critical"
    },
    "misplaced_items": {
        "task": "Return misplaced items to correct location",
        "priority": "medium"
    }
}


ROOT_CAUSE_TASKS = {
    "spill": "Investigate root cause of recurring spill issue",
    "dirty_shelf": "Review cleaning schedule for recurring dirty shelf issue",
    "blocked_aisle": "Investigate recurring aisle blockage pattern",
    "damaged_rack": "Escalate recurring rack damage for maintenance review",
    "misplaced_items": "Review stocking process for recurring misplaced items"
}


def count_previous_issues(
    retrieved_memories,
    issue_type
):

    count = 0

    for mem in retrieved_memories:

        issues = mem["observation"].get(
            "issues",
            []
        )

        for issue in issues:

            if issue.get(
                "issue_type"
            ) == issue_type:

                count += 1

    return count


def generate_tasks(
    observation,
    retrieved_memories=None
):

    tasks = []

    retrieved_memories = (
        retrieved_memories or []
    )

    for issue in observation.get(
        "issues",
        []
    ):

        issue_type = issue["issue_type"]

        immediate_task = IMMEDIATE_TASKS.get(
            issue_type
        )

        if immediate_task:

            tasks.append({
                **immediate_task,
                "task_type": "immediate_action",
                "issue_type": issue_type,
                "reason": issue.get(
                    "description",
                    ""
                )
            })

        previous_count = count_previous_issues(
            retrieved_memories,
            issue_type
        )

        if previous_count >= 2:

            tasks.append({
                "task": ROOT_CAUSE_TASKS[
                    issue_type
                ],
                "priority": "high",
                "task_type": "root_cause_investigation",
                "issue_type": issue_type,
                "reason": (
                    f"{issue_type} appeared in "
                    f"{previous_count} related prior observations"
                )
            })

    return tasks


def print_tasks(tasks):

    if not tasks:

        print("No operational tasks generated.")
        return

    for index, task in enumerate(
        tasks,
        start=1
    ):

        print(f"\nTask {index}")
        print("-" * 40)
        print(f"Action      : {task['task']}")
        print(f"Priority    : {task['priority']}")
        print(f"Type        : {task['task_type']}")
        print(f"Issue       : {task['issue_type']}")

        reason = task.get(
            "reason"
        )

        if reason:

            print(f"Reason      : {reason}")
