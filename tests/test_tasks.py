"""Tests for task creation functions."""

from crewai import Task

from src.agents.analyst import create_analyst
from src.agents.critic import create_critic
from src.agents.researcher import create_researcher
from src.agents.writer import create_writer
from src.tasks import (
    create_analysis_task,
    create_research_task,
    create_review_task,
    create_writing_task,
)


class TestResearchTask:
    """Tests for the research task."""

    def test_create_research_task_returns_task(self) -> None:
        """Test that create_research_task returns a Task instance."""
        agent = create_researcher()
        task = create_research_task(agent, "AI agents")
        assert isinstance(task, Task)

    def test_research_task_contains_topic(self) -> None:
        """Test that the research task description includes the topic."""
        agent = create_researcher()
        task = create_research_task(agent, "quantum computing")
        assert "quantum computing" in task.description

    def test_research_task_has_expected_output(self) -> None:
        """Test that the research task has expected_output set."""
        agent = create_researcher()
        task = create_research_task(agent, "AI agents")
        assert task.expected_output is not None
        assert len(task.expected_output) > 0

    def test_research_task_assigned_to_researcher(self) -> None:
        """Test that the research task is assigned to the researcher agent."""
        agent = create_researcher()
        task = create_research_task(agent, "test topic")
        assert task.agent is not None
        assert task.agent.role == "Senior Research Analyst"


class TestAnalysisTask:
    """Tests for the analysis task."""

    def test_create_analysis_task_returns_task(self) -> None:
        """Test that create_analysis_task returns a Task instance."""
        agent = create_analyst()
        task = create_analysis_task(agent)
        assert isinstance(task, Task)

    def test_analysis_task_has_expected_output(self) -> None:
        """Test that the analysis task has expected_output set."""
        agent = create_analyst()
        task = create_analysis_task(agent)
        assert task.expected_output is not None
        assert len(task.expected_output) > 0

    def test_analysis_task_assigned_to_analyst(self) -> None:
        """Test that the analysis task is assigned to the analyst agent."""
        agent = create_analyst()
        task = create_analysis_task(agent)
        assert task.agent is not None
        assert task.agent.role == "Data Analyst"


class TestWritingTask:
    """Tests for the writing task."""

    def test_create_writing_task_returns_task(self) -> None:
        """Test that create_writing_task returns a Task instance."""
        agent = create_writer()
        task = create_writing_task(agent)
        assert isinstance(task, Task)

    def test_writing_task_has_expected_output(self) -> None:
        """Test that the writing task has expected_output set."""
        agent = create_writer()
        task = create_writing_task(agent)
        assert task.expected_output is not None
        assert len(task.expected_output) > 0

    def test_writing_task_assigned_to_writer(self) -> None:
        """Test that the writing task is assigned to the writer agent."""
        agent = create_writer()
        task = create_writing_task(agent)
        assert task.agent is not None
        assert task.agent.role == "Technical Writer"


class TestReviewTask:
    """Tests for the review task."""

    def test_create_review_task_returns_task(self) -> None:
        """Test that create_review_task returns a Task instance."""
        agent = create_critic()
        task = create_review_task(agent)
        assert isinstance(task, Task)

    def test_review_task_has_expected_output(self) -> None:
        """Test that the review task has expected_output set."""
        agent = create_critic()
        task = create_review_task(agent)
        assert task.expected_output is not None
        assert len(task.expected_output) > 0

    def test_review_task_assigned_to_critic(self) -> None:
        """Test that the review task is assigned to the critic agent."""
        agent = create_critic()
        task = create_review_task(agent)
        assert task.agent is not None
        assert task.agent.role == "Quality Reviewer"
