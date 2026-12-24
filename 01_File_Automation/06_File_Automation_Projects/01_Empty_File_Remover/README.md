# Empty File Remover

A Python-based command-line automation tool designed to detect and remove empty files from directories and their subdirectories.

The application supports recursive directory scanning, configurable task scheduling, dry-run mode, file and directory protection, and timestamped activity logging.

The project focuses on safe file automation, modular programming, and practical Python development.

## Features

- Recursive directory scanning.
- Automatic detection of zero-byte files.
- Permanent deletion of eligible empty files.
- Dry-run mode enabled by default.
- Configurable task scheduling.
- Protected file and directory exclusion.
- Symbolic link protection.
- Directory validation.
- Command-line argument validation.
- Exception handling.
- Timestamped activity logging.
- Execution summary.
- Graceful scheduler termination.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| os | File and directory operations |
| time | Scheduler loop delay |
| argparse | Command-line argument handling |
| logging | Application activity and error logging |
| schedule | Periodic task scheduling |
| venv | Virtual environment management |
| pip | Dependency management |
| Git | Version control |

## Project Structure

```text
01_Empty_File_Remover/
│
├── .gitignore
├── README.md
├── requirements.txt
└── empty_file_remover.py
```

| File | Description |
|------|-------------|
| empty_file_remover.py | Main application source code |
| requirements.txt | Required external Python dependencies |
| .gitignore | Git exclusion rules |
| README.md | Project documentation |

The virtual environment, application logs, Python cache files, and temporary testing directories are maintained locally and excluded from version control.

## Installation and Setup

### Prerequisites

- Python 3.9 or later
- pip
- Terminal

The application was developed and manually tested on macOS using Python 3.14.

### 1. Navigate to the Project Directory

Open the Empty File Remover project directory in your terminal.

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

For macOS and Linux:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

Replace `test_data` in the following commands with the directory you want to scan.

For initial testing, create a dedicated sample directory using the instructions in the Manual Testing section.

### Display Help

```bash
python empty_file_remover.py --help
```

Displays the available command-line arguments and their descriptions.

### Preview Empty Files

```bash
python empty_file_remover.py test_data
```

Dry-run mode is enabled by default. The application detects and displays eligible empty files without deleting them.

### Delete Empty Files

```bash
python empty_file_remover.py test_data --delete
```

Permanently deletes eligible empty files from the specified directory and its subdirectories.

Always review the dry-run output before enabling deletion.

### Scheduled Dry Run

```bash
python empty_file_remover.py test_data --interval 1
```

Performs an immediate scan and repeats the scanning process every minute without deleting files.

### Scheduled File Deletion

```bash
python empty_file_remover.py test_data --delete --interval 5
```

Performs an immediate scan and repeats the deletion process every five minutes.

Use scheduled deletion only on directories specifically intended for cleanup.

### Stop Scheduled Execution

Press `Ctrl+C` to stop the scheduler gracefully.

## Command-Line Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `directory` | Path of the directory to scan | Required |
| `--delete` | Enables permanent file deletion | Disabled |
| `--interval` | Scanning interval in minutes | 0 |
| `-h`, `--help` | Displays available arguments | - |

### Scheduling Behaviour

- An interval of `0` performs a single scan.
- A positive interval enables periodic scanning.
- Negative intervals are rejected.

## Application Workflow

```text
                    Start
                      |
          Parse Command-Line Arguments
                      |
              Validate Directory
                      |
              Configure Logging
                      |
             Select Execution Mode
                      |
          Scan Directory Recursively
                      |
       Exclude Protected Files and Folders
                      |
             Detect Empty Files
                      |
           Recheck File Eligibility
                      |
              Preview or Delete
                      |
          Display Execution Summary
                      |
          Record Application Activity
                      |
          Is Scheduling Enabled?
                /           \
              Yes            No
               |              |
       Wait for Interval     Stop
               |
          Repeat Scan
```

## Function Overview

| Function | Responsibility |
|----------|----------------|
| `is_protected_file()` | Checks whether a filename is protected |
| `is_protected_directory()` | Checks whether a path contains a protected directory |
| `validate_directory()` | Validates the directory before scanning |
| `find_empty_files()` | Recursively detects eligible empty files |
| `remove_empty_files()` | Previews or permanently deletes eligible empty files |
| `configure_logging()` | Creates and configures the application log file |
| `run_scan()` | Performs scanning and displays the execution summary |
| `start_scheduler()` | Manages periodic scanning |
| `parse_arguments()` | Defines and processes command-line arguments |
| `main()` | Controls overall application execution |

## Safety Mechanisms

The application includes multiple precautions to reduce the risk of unintended file deletion.

### Dry-Run Mode

The application does not delete files unless the `--delete` argument is explicitly provided.

This allows users to review detected files before performing permanent deletion.

### Protected Files

The following filenames are excluded from deletion even if they are empty:

- `__init__.py`
- `.gitkeep`
- `.gitignore`
- `.env`
- `requirements.txt`
- `py.typed`
- `.DS_Store`

### Protected Directories

The following directories are excluded from scanning:

- `.git`
- `.venv`
- `venv`
- `__pycache__`
- `.vscode`
- `.idea`
- `node_modules`
- `logs`

### Directory Validation

The application rejects:

- Nonexistent directories.
- Paths that are not directories.
- Filesystem root directories.
- The user's home directory and its ancestors.
- Configured sensitive system directories.
- Protected directories.
- Symbolic link directories supplied as scanning locations.

### Symbolic Link Protection

Symbolic link files and directories are excluded during normal scanning to reduce the risk of accessing unintended locations.

### File Revalidation

Before deleting a detected empty file, the application checks:

- Whether the file is protected.
- Whether the parent directory is protected.
- Whether the file is a symbolic link.
- Whether the path still represents a regular file.
- Whether the file size is still zero bytes.

### Exception Handling

File access and deletion errors are handled without unnecessarily terminating the entire scanning process.

These safety mechanisms reduce risk but do not guarantee protection against every possible filesystem condition.

## Logging

The application automatically creates a log directory and log file.

```text
logs/
└── empty_file_remover.log
```

The log file records:

- Application startup and shutdown.
- Directory scanning activity.
- Execution mode.
- Number of detected empty files.
- Number of deleted files.
- Deleted file paths.
- File access errors.
- File deletion errors.
- Scheduler startup and shutdown.

New log entries are appended without removing previous records.

### Example Log Output

```text
2026-12-21 22:16:43 | INFO | Empty File Remover application started.
2026-12-21 22:16:43 | INFO | Scheduler started | Interval: 1 minute(s)
2026-12-21 22:16:43 | INFO | Scan completed | Detected: 2 | Deleted: 0 | Mode: DRY RUN
2026-12-21 22:18:44 | INFO | Scan completed | Detected: 3 | Deleted: 0 | Mode: DRY RUN
2026-12-21 22:19:12 | INFO | Scheduler stopped by the user.
2026-12-21 22:19:12 | INFO | Empty File Remover application stopped.
```

### View Recent Logs

```bash
tail -n 20 logs/empty_file_remover.log
```

## Example Output

### Dry-Run Mode

```text
============================================================
EMPTY FILE REMOVER
============================================================
Directory : /path/to/test_data
Mode      : DRY RUN
============================================================

[DRY RUN] Would delete: /path/to/test_data/empty.txt

============================================================
EXECUTION SUMMARY
============================================================
Empty files detected : 1
Files deleted        : 0
Execution mode       : DRY RUN
============================================================
```

### Delete Mode

```text
============================================================
EMPTY FILE REMOVER
============================================================
Directory : /path/to/test_data
Mode      : DELETE
============================================================

============================================================
EXECUTION SUMMARY
============================================================
Empty files detected : 1
Files deleted        : 1
Execution mode       : DELETE
============================================================
```

## Manual Testing

The application was manually tested using a dedicated temporary testing directory containing empty files, non-empty files, protected files, protected directories, nested directories, and symbolic links.

### Create a Sample Testing Directory

Run the following commands in the project directory. Use a fresh `test_data` directory to avoid modifying existing files.

```bash
mkdir -p test_data/nested

touch test_data/empty.txt
touch test_data/nested/empty.csv
touch test_data/__init__.py

echo "Sample content" > test_data/data.txt
```

### Testing Directory Structure

```text
test_data/
│
├── nested/
│   └── empty.csv
├── empty.txt
├── __init__.py
└── data.txt
```

### Run a Dry Run

```bash
python empty_file_remover.py test_data
```

Expected result:

```text
Empty files detected : 2
Files deleted        : 0
Execution mode       : DRY RUN
```

The protected `__init__.py` file and the non-empty `data.txt` file should not be selected for deletion.

### Test Results

| Test Case | Status |
|-----------|--------|
| Empty file detection | Passed |
| Recursive directory scanning | Passed |
| Dry-run execution | Passed |
| Permanent file deletion | Passed |
| Protected file exclusion | Passed |
| Protected directory exclusion | Passed |
| Symbolic link protection | Passed |
| Invalid directory validation | Passed |
| Filesystem root validation | Passed |
| Home directory validation | Passed |
| Sensitive directory validation | Passed |
| Negative interval validation | Passed |
| Repeated execution | Passed |
| Scheduled scanning | Passed |
| Dynamic file detection | Passed |
| Activity logging | Passed |
| Graceful scheduler shutdown | Passed |

Manual testing was performed on macOS during application development.

## Dependencies

The application uses the following external Python package:

```text
schedule==1.2.2
```

All other imported modules are part of Python's standard library.

Dependencies are maintained in `requirements.txt` to support consistent installation.

## Limitations

- Only zero-byte files are considered empty.
- Empty directories are not removed.
- Files are permanently deleted rather than moved to the Trash or Recycle Bin.
- Deleted files cannot be restored through the application.
- Scheduled execution requires the application to remain running.
- System directory protection is primarily designed for macOS and Linux.
- Windows compatibility has not been verified.
- Inaccessible directories may be skipped during scanning.
- Filesystem changes between validation and deletion may introduce race conditions.
- Testing is performed manually; automated unit tests are not included.

## Learning Outcomes

This project demonstrates practical knowledge of:

- Python file and directory automation.
- Recursive directory traversal.
- Command-line application development.
- Task scheduling.
- Application logging.
- Exception handling.
- Directory and file validation.
- Symbolic link handling.
- Safe file deletion practices.
- Modular programming.
- Function documentation.
- Python type hints.
- Virtual environment management.
- Dependency management.
- Code refactoring.
- Manual and regression testing.
- Git repository organization.
- Technical documentation.

## Author

**Samarth Sandip Ghule**

Python Automation | Python Programming

## Disclaimer

This project is intended for educational and practical file automation purposes.

Always review the dry-run output before enabling permanent deletion. Use the application only on directories intended for cleanup and maintain backups of important files.