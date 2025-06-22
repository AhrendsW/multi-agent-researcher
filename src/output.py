"""Output formatting and file operations for the research system."""

from pathlib import Path


def format_report(result: str) -> str:
    """Format the raw crew output into a presentable report.

    Args:
        result: The raw result string from the crew execution.

    Returns:
        A formatted report string.
    """
    separator = "=" * 80
    return (
        f"{separator}\n"
        f"RESEARCH REPORT\n"
        f"{separator}\n\n"
        f"{result}\n\n"
        f"{separator}\n"
        f"End of Report\n"
        f"{separator}\n"
    )


def save_report(content: str, path: str) -> None:
    """Save a report to a file.

    Args:
        content: The report content to save.
        path: The file path where the report should be saved.
    """
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(content, encoding="utf-8")
