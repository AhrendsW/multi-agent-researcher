"""Crew orchestration for the multi-agent research system."""

from crewai import Crew, Process

from src.agents.analyst import create_analyst
from src.agents.critic import create_critic
from src.agents.researcher import create_researcher
from src.agents.writer import create_writer
from src.config import Settings
from src.tasks import (
    create_analysis_task,
    create_research_task,
    create_review_task,
    create_writing_task,
)
from src.tools.search import create_search_tool


def create_research_crew(topic: str, settings: Settings | None = None) -> Crew:
    """Create a fully configured research crew.

    Sets up all four agents (researcher, analyst, writer, critic) with their
    respective tasks chained sequentially, and returns a configured Crew.

    Args:
        topic: The research topic to investigate.
        settings: Application settings. Uses defaults if not provided.

    Returns:
        A configured CrewAI Crew ready to execute.
    """
    if settings is None:
        settings = Settings()

    # Create tools
    search_tool = create_search_tool()

    # Create agents
    researcher = create_researcher(tools=[search_tool])
    analyst = create_analyst()
    writer = create_writer()
    critic = create_critic()

    # Create tasks chained sequentially
    research_task = create_research_task(researcher, topic)
    analysis_task = create_analysis_task(analyst)
    writing_task = create_writing_task(writer)
    review_task = create_review_task(critic)

    # Build and return the crew
    return Crew(
        agents=[researcher, analyst, writer, critic],
        tasks=[research_task, analysis_task, writing_task, review_task],
        process=Process.sequential,
        verbose=True,
    )
