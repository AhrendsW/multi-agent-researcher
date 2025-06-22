"""File I/O tool for the multi-agent research system."""

from pathlib import Path

from crewai.tools import BaseTool


class FileWriteTool(BaseTool):
    """A tool that writes content to files."""

    name: str = "file_writer"
    description: str = "Write content to a file at the specified path."

    def _run(self, file_path: str, content: str = "") -> str:
        """Write content to a file.

        Args:
            file_path: The path where the file should be written.
            content: The content to write to the file.

        Returns:
            A confirmation message with the file path.
        """
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return f"Successfully wrote {len(content)} characters to {file_path}"
