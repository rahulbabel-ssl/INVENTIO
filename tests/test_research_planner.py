
from inventio.research_models import (
    ResearchQuestion,
    ResearchDomain,
    ResearchStatus,
)
from inventio.research_planner import create_research_plan


def test_create_physics_research_plan():
    question = ResearchQuestion(
        question="How does projectile motion work?",
        domain=ResearchDomain.PHYSICS,
    )

    plan = create_research_plan(question)

    assert plan.research_question == question
    assert plan.status == ResearchStatus.PROPOSED
    assert len(plan.tasks) == 5
    assert plan.objective
    assert "physical principles" in plan.objective


def test_create_mathematics_research_plan():
    question = ResearchQuestion(
        question="How can quadratic equations be solved?",
        domain=ResearchDomain.MATHEMATICS,
    )

    plan = create_research_plan(question)

    assert plan.research_question == question
    assert plan.status == ResearchStatus.PROPOSED
    assert "mathematical problem" in plan.objective
    assert len(plan.tasks) == 5


def test_research_tasks_have_valid_dependencies():
    question = ResearchQuestion(
        question="How does Newton's second law work?",
        domain=ResearchDomain.PHYSICS,
    )

    plan = create_research_plan(question)

    assert plan.tasks[0].dependencies == []

    for index in range(1, len(plan.tasks)):
        assert plan.tasks[index].dependencies == [
            plan.tasks[index - 1].task_id
        ]

    task_ids = [task.task_id for task in plan.tasks]

    assert len(task_ids) == len(set(task_ids))


def test_mathematics_and_physics_have_different_tasks():
    physics_question = ResearchQuestion(
        question="How does projectile motion work?",
        domain=ResearchDomain.PHYSICS,
    )

    mathematics_question = ResearchQuestion(
        question="How can quadratic equations be solved?",
        domain=ResearchDomain.MATHEMATICS,
    )

    physics_plan = create_research_plan(physics_question)
    mathematics_plan = create_research_plan(mathematics_question)

    assert physics_plan.tasks[0].title != mathematics_plan.tasks[0].title
    assert physics_plan.tasks[2].title != mathematics_plan.tasks[2].title


def test_separate_plans_have_unique_task_ids():
    question = ResearchQuestion(
        question="How does projectile motion work?",
        domain=ResearchDomain.PHYSICS,
    )

    first_plan = create_research_plan(question)
    second_plan = create_research_plan(question)

    first_ids = {task.task_id for task in first_plan.tasks}
    second_ids = {task.task_id for task in second_plan.tasks}

    assert first_ids.isdisjoint(second_ids)
