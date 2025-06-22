"""Tests for crew creation and task assignment."""

from crewai import Crew, Process

from src.config import Settings
from src.crew import create_research_crew


class TestCrewCreation:
    """Tests for crew creation."""

    def test_create_research_crew_returns_crew(self, settings: Settings) -> None:
        crew = create_research_crew("test topic", settings)
        assert isinstance(crew, Crew)

    def test_crew_has_four_agents(self, settings: Settings) -> None:
        crew = create_research_crew("test topic", settings)
        assert len(crew.agents) == 4

    def test_crew_has_four_tasks(self, settings: Settings) -> None:
        crew = create_research_crew("test topic", settings)
        assert len(crew.tasks) == 4

    def test_crew_uses_sequential_process(self, settings: Settings) -> None:
        crew = create_research_crew("test topic", settings)
        assert crew.process == Process.sequential

    def test_crew_agent_roles(self, settings: Settings) -> None:
        crew = create_research_crew("test topic", settings)
        roles = [agent.role for agent in crew.agents]
        assert "Senior Research Analyst" in roles
        assert "Data Analyst" in roles
        assert "Technical Writer" in roles
        assert "Quality Reviewer" in roles

    def test_tasks_assigned_to_correct_agents(self, settings: Settings) -> None:
        crew = create_research_crew("test topic", settings)
        task_agent_roles = [task.agent.role for task in crew.tasks]
        assert task_agent_roles == [
            "Senior Research Analyst",
            "Data Analyst",
            "Technical Writer",
            "Quality Reviewer",
        ]

    def test_crew_with_default_settings(self) -> None:
        crew = create_research_crew("test topic")
        assert isinstance(crew, Crew)
