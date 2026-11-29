from inventio.research_models import ResearchPlan


def validate_research_plan(plan: ResearchPlan) -> list[str]:
    """Validate task IDs and dependencies in a research plan."""
    errors: list[str] = []

    task_ids = [task.task_id for task in plan.tasks]
    known_ids = set(task_ids)

    # Check for duplicate task IDs.
    if len(task_ids) != len(known_ids):
        errors.append("Duplicate task IDs found.")

    # Check dependency references and self-dependencies.
    for task in plan.tasks:
        if task.task_id in task.dependencies:
            errors.append(
                f"Task '{task.task_id}' cannot depend on itself."
            )

        for dependency in task.dependencies:
            if dependency not in known_ids:
                errors.append(
                    f"Task '{task.task_id}' depends on unknown task "
                    f"'{dependency}'."
                )

    # Detect circular dependencies using depth-first search.
    graph = {
        task.task_id: [
            dep for dep in task.dependencies if dep in known_ids
        ]
        for task in plan.tasks
    }

    visiting: set[str] = set()
    visited: set[str] = set()

    def has_cycle(task_id: str) -> bool:
        if task_id in visiting:
            return True

        if task_id in visited:
            return False

        visiting.add(task_id)

        for dependency in graph[task_id]:
            if has_cycle(dependency):
                return True

        visiting.remove(task_id)
        visited.add(task_id)
        return False

    for task_id in graph:
        if has_cycle(task_id):
            errors.append("Circular task dependencies found.")
            break

    return errors
