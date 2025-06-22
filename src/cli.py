"""Command-line interface for the multi-agent research system."""

from pathlib import Path
from typing import Optional

import typer
import yaml
from rich.console import Console
from rich.table import Table

from src.config import get_settings
from src.crew import create_research_crew
from src.output import format_report, save_report

app = typer.Typer(
    name="researcher",
    help="Multi-agent research system powered by CrewAI.",
)
console = Console()


@app.command()
def research(
    topic: Optional[str] = typer.Option(None, "--topic", "-t", help="The research topic."),
    config: Optional[str] = typer.Option(
        None, "--config", "-c", help="Path to a YAML configuration file."
    ),
    output: Optional[str] = typer.Option(
        None, "--output", "-o", help="Output file path for the report."
    ),
) -> None:
    """Run a multi-agent research workflow on a given topic."""
    settings = get_settings()

    # Determine topic from arguments or config file
    research_topic = topic
    if config:
        config_path = Path(config)
        if config_path.exists():
            with open(config_path, encoding="utf-8") as f:
                config_data = yaml.safe_load(f)
            research_topic = research_topic or config_data.get("topic")

    if not research_topic:
        console.print("[red]Error:[/red] Please provide a topic via --topic or --config.")
        raise typer.Exit(code=1)

    console.print(f"\n[bold blue]Starting research on:[/bold blue] {research_topic}\n")

    # Create and run the crew
    crew = create_research_crew(research_topic, settings)
    result = crew.kickoff(inputs={"topic": research_topic})

    # Format and display the report
    report = format_report(str(result))
    console.print(report)

    # Save the report if output path specified
    output_path = output or f"{settings.OUTPUT_DIR}/report.md"
    save_report(report, output_path)
    console.print(f"\n[green]Report saved to:[/green] {output_path}")


@app.command(name="list-agents")
def list_agents() -> None:
    """Show available agents in the research system."""
    table = Table(title="Available Research Agents")
    table.add_column("Agent", style="cyan", no_wrap=True)
    table.add_column("Role", style="green")
    table.add_column("Description", style="white")

    agents = [
        (
            "Researcher",
            "Senior Research Analyst",
            "Finds comprehensive, accurate information on topics.",
        ),
        (
            "Analyst",
            "Data Analyst",
            "Analyzes and synthesizes research findings into insights.",
        ),
        (
            "Writer",
            "Technical Writer",
            "Creates well-structured, comprehensive reports.",
        ),
        (
            "Critic",
            "Quality Reviewer",
            "Reviews and improves reports for quality and accuracy.",
        ),
    ]

    for name, role, desc in agents:
        table.add_row(name, role, desc)

    console.print(table)
