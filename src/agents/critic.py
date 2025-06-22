"""Quality Reviewer agent definition."""

from crewai import Agent


def create_critic() -> Agent:
    """Create a Quality Reviewer agent.

    Returns:
        A configured CrewAI Agent for review tasks.
    """
    return Agent(
        role="Quality Reviewer",
        goal=(
            "Review and improve reports for accuracy, completeness, clarity, and quality. "
            "Identify gaps, inconsistencies, and areas for improvement."
        ),
        backstory=(
            "You are a meticulous quality reviewer with an eye for detail. You have "
            "extensive experience in peer review and editorial work. You ensure that every "
            "piece of content meets the highest standards of quality, accuracy, and "
            "readability before it reaches its audience."
        ),
        verbose=True,
    )
