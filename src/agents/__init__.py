"""Agent definitions for the multi-agent research system."""

from src.agents.analyst import create_analyst
from src.agents.critic import create_critic
from src.agents.researcher import create_researcher
from src.agents.writer import create_writer

__all__ = ["create_researcher", "create_analyst", "create_writer", "create_critic"]
