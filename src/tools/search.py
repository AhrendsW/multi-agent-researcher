"""Search tools for the multi-agent research system."""

from typing import Any

from crewai.tools import BaseTool


class MockSearchTool(BaseTool):
    """A mock search tool that returns dummy results for testing."""

    name: str = "mock_search"
    description: str = "Search the web for information on a given topic. Returns relevant results."

    def _run(self, query: str) -> str:
        """Execute a mock search and return dummy results.

        Args:
            query: The search query string.

        Returns:
            A string containing mock search results.
        """
        return (
            f"Search results for '{query}':\n"
            f"1. Comprehensive overview of {query} - A detailed article covering "
            f"the main aspects of {query}.\n"
            f"2. Recent developments in {query} - Latest news and updates.\n"
            f"3. Expert analysis of {query} - In-depth expert perspectives.\n"
        )


def create_search_tool() -> Any:
    """Create a search tool instance.

    Returns a MockSearchTool for environments without API keys configured.

    Returns:
        A search tool instance.
    """
    return MockSearchTool()
