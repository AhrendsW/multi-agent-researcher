"""Tests for the output formatting and file operations."""

from pathlib import Path

from src.output import format_report, save_report


class TestFormatReport:
    """Tests for the format_report function."""

    def test_format_report_with_sample_text(self) -> None:
        """Test that format_report wraps text with separators and header."""
        result = format_report("This is the research content.")
        assert "RESEARCH REPORT" in result
        assert "This is the research content." in result
        assert "End of Report" in result

    def test_format_report_contains_separators(self) -> None:
        """Test that format_report includes visual separators."""
        result = format_report("Content")
        assert "=" * 80 in result

    def test_format_report_with_empty_string(self) -> None:
        """Test that format_report handles an empty string."""
        result = format_report("")
        assert "RESEARCH REPORT" in result
        assert "End of Report" in result


class TestSaveReport:
    """Tests for the save_report function."""

    def test_save_report_writes_file(self, tmp_path: Path) -> None:
        """Test that save_report writes content to the specified path."""
        report_path = str(tmp_path / "report.md")
        save_report("Test report content", report_path)
        assert Path(report_path).exists()
        assert Path(report_path).read_text() == "Test report content"

    def test_save_report_creates_directory_if_needed(self, tmp_path: Path) -> None:
        """Test that save_report creates parent directories."""
        report_path = str(tmp_path / "nested" / "deep" / "report.md")
        save_report("Nested report content", report_path)
        assert Path(report_path).exists()
        assert Path(report_path).read_text() == "Nested report content"

    def test_save_report_overwrites_existing(self, tmp_path: Path) -> None:
        """Test that save_report overwrites an existing file."""
        report_path = str(tmp_path / "report.md")
        save_report("First version", report_path)
        save_report("Second version", report_path)
        assert Path(report_path).read_text() == "Second version"
