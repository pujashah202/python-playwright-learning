from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


class AutomationUtils:
    """Shared logging and incremental file-reading helpers."""

    def __init__(self, log_file: str | Path = "test_results.log") -> None:
        self.log_file = Path(log_file)

    def start_run(self, log_directory: str | Path) -> Path:
        """Create a dated log file and use it for the current automation run."""
        log_directory = Path(log_directory)
        log_directory.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now(
            ZoneInfo("Asia/Kathmandu")
        ).strftime("%Y-%m-%d_%H-%M-%S_%f")
        self.log_file = log_directory / f"{timestamp}.log"
        self.log_file.touch(exist_ok=False)
        return self.log_file

    def write_log(self, message: str) -> None:
        """Append a timestamped message to the active log and print it."""
        current_time = datetime.now(
            ZoneInfo("Asia/Kathmandu")
        ).strftime("%Y-%m-%d %H:%M:%S")

        self.log_file.parent.mkdir(parents=True, exist_ok=True)
        with self.log_file.open("a", encoding="utf-8") as file:
            file.write(f"{current_time} - {message}\n")

        print(message)

    @staticmethod
    def get_file_position(file_path: str | Path) -> int:
        """Return the current size of a file, or zero when it does not exist."""
        try:
            return Path(file_path).stat().st_size
        except FileNotFoundError:
            return 0

    @staticmethod
    def read_new_logs(file_path: str | Path, position: int) -> list[str]:
        """Read lines appended after a byte offset, handling file truncation."""
        path = Path(file_path)
        if not path.exists():
            return []

        current_size = path.stat().st_size
        if current_size < position:
            position = 0

        with path.open("rb") as file:
            file.seek(position)
            new_data = file.read()

        return new_data.decode("utf-8", errors="replace").splitlines()


automation_utils = AutomationUtils()
