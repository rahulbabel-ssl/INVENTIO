from inventio.research_models import (
    ResearchDomain,
    ResearchPlan,
    ResearchQuestion,
    ResearchTask,
)
from inventio.research_validator import validate_research_plan


def create_plan(tasks):
    question = ResearchQuestion(
        question="How does projectile motion work?",
        domain=ResearchDomain.PHYSICS,
    )

    return ResearchPlan(
        research_question=question,
        objective="Study projectile motion mathematically.",
        tasks=tasks,
    )


def test_valid_research_plan():
    plan = create_plan([
        ResearchTask(
            task_id="task-1",
            title="Define variables",
            description="Identify initial velocity and launch angle.",
        ),
        ResearchTask(
            task_id="task-2",
            title="Derive equations",
            description="Derive horizontal and vertical motion equations.",
            dependencies=["task-1"],
        ),
    ])

    assert validate_research_plan(plan) == []


def test_unknown_dependency():
    plan = create_plan([
        ResearchTask(
            task_id="task-1",
            title="Calculate range",
            description="Calculate the projectile's horizontal range.",
            dependencies=["missing-task"],
        ),
    ])

    errors = validate_research_plan(plan)

    assert any("unknown task" in error for error in errors)


def test_self_dependency():
    plan = create_plan([
        ResearchTask(
            task_id="task-1",
            title="Calculate range",
            description="Calculate the projectile's horizontal range.",
            dependencies=["task-1"],
        ),
    ])

    errors = validate_research_plan(plan)

    assert any("cannot depend on itself" in error for error in errors)


def test_circular_dependencies():
    plan = create_plan([
        ResearchTask(
            task_id="task-1",
            title="Derive equation",
            description="Derive the equation of projectile motion.",
            dependencies=["task-2"],
        ),
        ResearchTask(
            task_id="task-2",
            title="Verify equation",
            description="Verify the derived equation.",
            dependencies=["task-1"],
        ),
    ])

    errors = validate_research_plan(plan)

    assert any("Circular" in error for error in errors)
def test_duplicate_task_ids():
    plan = create_plan([
        ResearchTask(
            task_id="task-1",
            title="First task",
            description="Define the initial variables.",
        ),
        ResearchTask(
            task_id="task-1",
            title="Second task",
            description="Derive the required equations.",
        ),
    ])

    errors = validate_research_plan(plan)

    assert any("Duplicate task IDs" in error for error in errors)
