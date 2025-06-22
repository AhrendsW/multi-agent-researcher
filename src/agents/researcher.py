"""Senior Research Analyst agent definition."""

from crewai import Agent


def create_researcher(tools: list | None = None) -> Agent:
    """Create a Senior Research Analyst agent.

    Args:
        tools: List of tools available to the researcher agent.

    Returns:
        A configured CrewAI Agent for research tasks.
    """
    return Agent(
        role="Senior Research Analyst",
        goal=(
            "Find comprehensive, accurate, and up-to-date information on the given topic. "
            "Gather data from multiple sources and ensure factual correctness."
        ),
        backstory=(
            "You are a thorough and meticulous research analyst with decades of experience "
            "in investigative research. You leave no stone unturned and always verify your "
            "findings from multiple sources before presenting them. You are known for your "
            "ability to find obscure but relevant information."
        ),
        tools=tools or [],
        verbose=True,
    )
