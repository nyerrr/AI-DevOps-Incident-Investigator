
import re
from pathlib import Path


# Pattern for a log line
LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} "
    r"\d{2}:\d{2}:\d{2}) "
    r"(?P<level>INFO|WARNING|ERROR|CRITICAL|DEBUG) "
    r"(?P<message>.*)$"
)


def parse_line(line: str, line_number: int) -> dict | None:
    match = LOG_PATTERN.match(line.strip())

    if not match:
        return None

    return {
        "timestamp": match.group("timestamp"),
        "level": match.group("level"),
        "message": match.group("message"),
        "line_number": line_number,
    }


def parse_file(file_path: Path) -> list[dict]:
    parsed_logs = []

    with file_path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            parsed_entry = parse_line(line, line_number)

            if parsed_entry is not None:
                parsed_logs.append(parsed_entry)

    return parsed_logs


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    log_file = project_root / "sample_logs" / "demo.log"

    logs = parse_file(log_file)

    for log in logs:
        print(log)
