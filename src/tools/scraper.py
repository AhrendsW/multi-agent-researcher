"""Web scraper tool for the multi-agent research system."""

from crewai.tools import BaseTool


class WebScraperTool(BaseTool):
    """A tool that scrapes web pages and extracts content."""

    name: str = "web_scraper"
    description: str = "Scrape a web page and extract its main text content."

    def _run(self, url: str) -> str:
        """Scrape a web page and return its content.

        In production, this would use requests/BeautifulSoup to fetch and parse
        the page. For testing and development, returns mock content.

        Args:
            url: The URL of the web page to scrape.

        Returns:
            The extracted text content of the page.
        """
        return (
            f"Scraped content from {url}:\n"
            f"This is the main content extracted from the web page at {url}. "
            f"It contains relevant information about the topic being researched. "
            f"The page includes multiple sections with detailed analysis and data."
        )
