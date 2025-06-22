"""Tests for custom tools."""

import tempfile
from pathlib import Path

from src.tools.file_io import FileWriteTool
from src.tools.scraper import WebScraperTool
from src.tools.search import MockSearchTool, create_search_tool


class TestMockSearchTool:
    """Tests for the MockSearchTool."""

    def test_mock_search_tool_has_name(self) -> None:
        tool = MockSearchTool()
        assert tool.name == "mock_search"

    def test_mock_search_tool_has_description(self) -> None:
        tool = MockSearchTool()
        assert len(tool.description) > 0

    def test_mock_search_tool_returns_results(self) -> None:
        tool = MockSearchTool()
        result = tool._run(query="artificial intelligence")
        assert "artificial intelligence" in result
        assert "Search results" in result

    def test_create_search_tool_returns_mock(self) -> None:
        tool = create_search_tool()
        assert isinstance(tool, MockSearchTool)


class TestWebScraperTool:
    """Tests for the WebScraperTool."""

    def test_scraper_has_name(self) -> None:
        tool = WebScraperTool()
        assert tool.name == "web_scraper"

    def test_scraper_returns_content(self) -> None:
        tool = WebScraperTool()
        result = tool._run(url="https://example.com")
        assert "example.com" in result
        assert "Scraped content" in result


class TestFileWriteTool:
    """Tests for the FileWriteTool."""

    def test_file_write_tool_has_name(self) -> None:
        tool = FileWriteTool()
        assert tool.name == "file_writer"

    def test_file_write_tool_writes_file(self) -> None:
        tool = FileWriteTool()
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = str(Path(tmpdir) / "test_output.txt")
            result = tool._run(file_path=file_path, content="Hello, World!")
            assert "Successfully wrote" in result
            assert Path(file_path).read_text() == "Hello, World!"

    def test_file_write_tool_creates_directories(self) -> None:
        tool = FileWriteTool()
        with tempfile.TemporaryDirectory() as tmpdir:
            file_path = str(Path(tmpdir) / "subdir" / "nested" / "test.txt")
            tool._run(file_path=file_path, content="nested content")
            assert Path(file_path).exists()
            assert Path(file_path).read_text() == "nested content"
