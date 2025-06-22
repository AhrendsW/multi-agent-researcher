"""Tests for the CLI interface."""

from typer.testing import CliRunner

from src.cli import app

runner = CliRunner()


def test_help_shows_commands() -> None:
    """Test that --help shows all available commands."""
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "research" in result.output
    assert "list-agents" in result.output


def test_research_help_shows_options() -> None:
    """Test that research --help shows expected options."""
    result = runner.invoke(app, ["research", "--help"])
    assert result.exit_code == 0
    assert "--topic" in result.output
    assert "--config" in result.output
    assert "--output" in result.output


def test_list_agents_displays_agent_table() -> None:
    """Test that list-agents command displays the agent information table."""
    result = runner.invoke(app, ["list-agents"])
    assert result.exit_code == 0
    assert "Researcher" in result.output
    assert "Analyst" in result.output
    assert "Writer" in result.output
    assert "Critic" in result.output


def test_list_agents_shows_roles() -> None:
    """Test that list-agents shows the role column."""
    result = runner.invoke(app, ["list-agents"])
    assert result.exit_code == 0
    assert "Senior Research Analyst" in result.output
    assert "Data Analyst" in result.output
    assert "Technical Writer" in result.output
    assert "Quality Reviewer" in result.output


def test_research_without_topic_shows_error() -> None:
    """Test that research command without topic shows an error."""
    result = runner.invoke(app, ["research"])
    assert result.exit_code == 1
    assert "Error" in result.output
