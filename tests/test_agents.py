"""Tests for agent creation functions."""

from crewai import Agent

from src.agents.analyst import create_analyst
from src.agents.critic import create_critic
from src.agents.researcher import create_researcher
from src.agents.writer import create_writer
from src.tools.search import MockSearchTool


class TestResearcherAgent:
    """Tests for the researcher agent."""

    def test_create_researcher_returns_agent(self) -> None:
        agent = create_researcher()
        assert isinstance(agent, Agent)

    def test_create_researcher_has_correct_role(self) -> None:
        agent = create_researcher()
        assert agent.role == "Senior Research Analyst"

    def test_create_researcher_with_tools(self) -> None:
        tool = MockSearchTool()
        agent = create_researcher(tools=[tool])
        assert len(agent.tools) == 1

    def test_create_researcher_without_tools(self) -> None:
        agent = create_researcher()
        assert agent.tools == []


class TestAnalystAgent:
    """Tests for the analyst agent."""

    def test_create_analyst_returns_agent(self) -> None:
        agent = create_analyst()
        assert isinstance(agent, Agent)

    def test_create_analyst_has_correct_role(self) -> None:
        agent = create_analyst()
        assert agent.role == "Data Analyst"


class TestWriterAgent:
    """Tests for the writer agent."""

    def test_create_writer_returns_agent(self) -> None:
        agent = create_writer()
        assert isinstance(agent, Agent)

    def test_create_writer_has_correct_role(self) -> None:
        agent = create_writer()
        assert agent.role == "Technical Writer"


class TestCriticAgent:
    """Tests for the critic agent."""

    def test_create_critic_returns_agent(self) -> None:
        agent = create_critic()
        assert isinstance(agent, Agent)

    def test_create_critic_has_correct_role(self) -> None:
        agent = create_critic()
        assert agent.role == "Quality Reviewer"
