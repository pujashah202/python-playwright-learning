# Automation utilities

`utils.py` centralizes run logging and incremental reads from application log
files. Import its shared `automation_utils` instance instead of creating a
separate logger in each automation script:

```python
from utils import automation_utils

automation_utils.write_log("Automation started")
position = automation_utils.get_file_position("/path/to/activity.log")
new_lines = automation_utils.read_new_logs("/path/to/activity.log", position)
```

## Starting a run

`AutomationUtils.start_run(log_directory)` creates the directory if needed,
selects a new timestamped `.log` file, and returns its `Path`. `main.py` calls it
once before running the keypad, grid, and set-price automations. All three share
the same instance, so their output is written to that run's file.

The timestamp and log-entry timestamps use the `Asia/Kathmandu` timezone. The
run log filename includes microseconds so rapid repeated starts still create
separate files.
Calling `write_log(message)` appends a timestamp and message to the active file,
then prints the message to the console. File-system errors are allowed to
surface to the caller.

## Reading application logs

`get_file_position(path)` returns the file size in bytes, or zero when the file
does not exist. Capture this before the action being tested. Then call
`read_new_logs(path, position)` to read only data appended since that offset.
If the file was truncated after the position was captured, reading starts again
from the beginning. Decoding replaces invalid UTF-8 bytes rather than failing.

These methods read application log files; they do not modify them. The
`automation_utils` singleton's active output file is separate and is used only
by `write_log`.
