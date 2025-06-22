"""Task definitions for the multi-agent research system."""

from crewai import Agent, Task


def create_research_task(agent: Agent, topic: str) -> Task:
    """Create a research task for gathering information on a topic.

    Args:
        agent: The agent assigned to this task.
        topic: The research topic.

    Returns:
        A configured CrewAI Task for research.
    """
    return Task(
        description=(
            f"Conduct comprehensive research on the following topic: {topic}\n\n"
            "Your research should cover:\n"
            "1. Key concepts and definitions\n"
            "2. Current state of the field\n"
            "3. Recent developments and trends\n"
            "4. Key players and stakeholders\n"
            "5. Relevant data and statistics\n\n"
            "Gather information from multiple sources and ensure accuracy."
        ),
        expected_output=(
            "A comprehensive research brief containing all gathered information, "
            "organized by subtopic, with source references where applicable."
        ),
        agent=agent,
    )


def create_analysis_task(agent: Agent) -> Task:
    """Create an analysis task for synthesizing research findings.

    Args:
        agent: The agent assigned to this task.

    Returns:
        A configured CrewAI Task for analysis.
    """
    return Task(
        description=(
            "Analyze and synthesize the research findings from the previous task.\n\n"
            "Your analysis should include:\n"
            "1. Identification of key patterns and trends\n"
            "2. Correlation between different data points\n"
            "3. Gap analysis - what information is missing\n"
            "4. Risk and opportunity assessment\n"
            "5. Key insights and takeaways"
        ),
        expected_output=(
            "A structured analysis report with clear insights, identified patterns, "
            "and actionable takeaways organized in a logical framework."
        ),
        agent=agent,
    )


def create_writing_task(agent: Agent) -> Task:
    """Create a writing task for producing the final report.

    Args:
        agent: The agent assigned to this task.

    Returns:
        A configured CrewAI Task for writing.
    """
    return Task(
        description=(
            "Create a well-structured, comprehensive report based on the research "
            "and analysis provided.\n\n"
            "The report should include:\n"
            "1. Executive summary\n"
            "2. Introduction and background\n"
            "3. Key findings and analysis\n"
            "4. Detailed discussion of each major point\n"
            "5. Conclusions and recommendations\n\n"
            "Use clear, professional language and proper formatting."
        ),
        expected_output=(
            "A polished, well-formatted report with all sections properly structured, "
            "clear headings, and professional language suitable for stakeholder review."
        ),
        agent=agent,
    )


def create_review_task(agent: Agent) -> Task:
    """Create a review task for quality assurance.

    Args:
        agent: The agent assigned to this task.

    Returns:
        A configured CrewAI Task for review.
    """
    return Task(
        description=(
            "Review the report for quality, accuracy, and completeness.\n\n"
            "Your review should check:\n"
            "1. Factual accuracy of all claims\n"
            "2. Logical consistency and flow\n"
            "3. Completeness of coverage\n"
            "4. Clarity and readability\n"
            "5. Grammar and formatting\n\n"
            "Provide the final improved version of the report."
        ),
        expected_output=(
            "The final reviewed and improved report with all issues addressed, "
            "ready for publication or presentation."
        ),
        agent=agent,
    )
