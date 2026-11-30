
from inventio.research_models import (
    ResearchPlan,
    ResearchQuestion,
    ResearchTask,
    ResearchDomain,
    ResearchStatus,
)
from inventio.research_validator import validate_research_plan


def create_mathematics_tasks() -> list[ResearchTask]:
    """Create a structured plan for mathematical investigations."""

    tasks = [
        ResearchTask(
            title="Understand the mathematical problem",
            description=(
                "Identify the mathematical problem, definitions, "
                "given information, unknowns, and assumptions."
            ),
        ),
        ResearchTask(
            title="Identify relevant mathematical concepts",
            description=(
                "Identify applicable mathematical principles, "
                "theorems, identities, and established results."
            ),
        ),
        ResearchTask(
            title="Develop a solution method",
            description=(
                "Select an appropriate analytical, symbolic, "
                "or numerical approach."
            ),
        ),
        ResearchTask(
            title="Solve the mathematical problem",
            description=(
                "Perform the required derivations, calculations, "
                "or computational operations."
            ),
        ),
        ResearchTask(
            title="Verify the mathematical solution",
            description=(
                "Check the result through substitution, "
                "independent methods, and mathematical consistency."
            ),
        ),
    ]

    for index in range(1, len(tasks)):
        tasks[index].dependencies = [tasks[index - 1].task_id]

    return tasks


def create_physics_tasks() -> list[ResearchTask]:
    """Create a structured plan for physics investigations."""

    tasks = [
        ResearchTask(
            title="Define the physical system",
            description=(
                "Identify the physical system, variables, "
                "known quantities, unknowns, units, and assumptions."
            ),
        ),
        ResearchTask(
            title="Identify relevant physical principles",
            description=(
                "Identify applicable physical laws, principles, "
                "constitutive relations, and equations."
            ),
        ),
        ResearchTask(
            title="Develop the physical model",
            description=(
                "Formulate the governing equations and select "
                "appropriate analytical or numerical methods."
            ),
        ),
        ResearchTask(
            title="Solve the physical model",
            description=(
                "Perform the required calculations or simulations "
                "using consistent physical units."
            ),
        ),
        ResearchTask(
            title="Verify the physical results",
            description=(
                "Check dimensional consistency, physical constraints, "
                "conservation laws, and limiting cases where applicable."
            ),
        ),
    ]

    for index in range(1, len(tasks)):
        tasks[index].dependencies = [tasks[index - 1].task_id]

    return tasks


def create_research_plan(
    question: ResearchQuestion,
) -> ResearchPlan:
    """Create a deterministic research plan from a question."""

    if question.domain == ResearchDomain.MATHEMATICS:
        objective = (
            "Investigate the mathematical problem using "
            "definitions, derivations, calculations, and verification."
        )
        tasks = create_mathematics_tasks()

    elif question.domain == ResearchDomain.PHYSICS:
        objective = (
            "Investigate the physics problem using physical principles, "
            "mathematical modelling, calculations, and verification."
        )
        tasks = create_physics_tasks()

    else:
        raise ValueError(f"Unsupported research domain: {question.domain}")

    plan = ResearchPlan(
        research_question=question,
        objective=objective,
        tasks=tasks,
        status=ResearchStatus.PROPOSED,
    )

    errors = validate_research_plan(plan)

    if errors:
        raise ValueError(
            f"Generated research plan is invalid: {errors}"
        )

    return plan
