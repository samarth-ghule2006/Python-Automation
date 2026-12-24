##############################################################################
#
#   Project     : Empty File Remover
#   Description : Detects and removes empty files from directories
#                 manually or at scheduled intervals.
#   Author      : Samarth Sandip Ghule
#
##############################################################################

import os
import time
import argparse
import logging
import schedule


# Files that must not be deleted even if they are empty
PROTECTED_FILES = {
    "__init__.py",
    ".gitkeep",
    ".gitignore",
    ".env",
    "requirements.txt",
    "py.typed",
    ".DS_Store",
}

# Directories excluded from scanning
PROTECTED_DIRECTORIES = {
    ".git", ".venv", "venv", "__pycache__",
    ".vscode", ".idea", "node_modules", "logs",
}

# Sensitive macOS and Linux system locations
SENSITIVE_DIRECTORIES = {
    "/System", "/Library", "/Applications",
    "/usr", "/bin", "/sbin", "/etc", "/var",
    "/private", "/dev", "/proc", "/sys",
}


##############################################################################
#
#   Function    : is_protected_file
#   Input       : File path (str)
#   Returns     : True or False (bool)
#   Description : Checks whether a filename is protected.
#   Author      : Samarth Sandip Ghule
#
##############################################################################

def is_protected_file(file_path: str) -> bool:
    return os.path.basename(file_path) in PROTECTED_FILES


##############################################################################
#
#   Function    : is_protected_directory
#   Input       : Directory path (str)
#   Returns     : True or False (bool)
#   Description : Checks whether a path contains a protected directory.
#   Author      : Samarth Sandip Ghule
#
##############################################################################

def is_protected_directory(directory: str) -> bool:
    parts = os.path.realpath(directory).split(os.sep)
    return any(part in PROTECTED_DIRECTORIES for part in parts)


##############################################################################
#
#   Function    : validate_directory
#   Input       : Directory path (str)
#   Returns     : True or False (bool)
#   Description : Validates the directory and rejects unsafe locations.
#   Author      : Samarth Sandip Ghule
#
##############################################################################

def validate_directory(directory: str) -> bool:

    if not os.path.exists(directory):
        print("Error: The specified path does not exist.")
        return False

    if not os.path.isdir(directory):
        print("Error: The specified path is not a directory.")
        return False

    if os.path.islink(os.path.normpath(directory)):
        print("Error: Symbolic link directories are not allowed.")
        return False

    path = os.path.realpath(directory)
    home = os.path.realpath(os.path.expanduser("~"))

    if path == os.path.dirname(path):
        print("Error: Scanning the filesystem root is not allowed.")
        return False

    # Reject the home directory and its ancestors
    if os.path.commonpath([path, home]) == path:
        print("Error: Scanning the home directory is not allowed.")
        return False

    # Reject sensitive system locations
    for sensitive in SENSITIVE_DIRECTORIES:
        sensitive = os.path.realpath(sensitive)

        if os.path.commonpath([path, sensitive]) == sensitive:
            print("Error: Scanning sensitive directories is not allowed.")
            return False

    if is_protected_directory(path):
        print("Error: Scanning protected directories is not allowed.")
        return False

    return True


##############################################################################
#
#   Function    : find_empty_files
#   Input       : Directory path (str)
#   Returns     : List of empty file paths (list)
#   Description : Recursively detects eligible empty files.
#   Author      : Samarth Sandip Ghule
#
##############################################################################

def find_empty_files(directory: str) -> list[str]:

    empty_files = []

    for root, dirs, files in os.walk(directory):

        if is_protected_directory(root):
            dirs.clear()
            continue

        # Prevent traversal into protected directories and symbolic links
        dirs[:] = [
            folder for folder in dirs
            if not is_protected_directory(os.path.join(root, folder))
            and not os.path.islink(os.path.join(root, folder))
        ]

        for file in files:
            path = os.path.join(root, file)

            if is_protected_file(path) or os.path.islink(path):
                continue

            try:
                if os.path.isfile(path) and os.path.getsize(path) == 0:
                    empty_files.append(path)

            except OSError as error:
                logging.warning(f"Unable to access {path}: {error}")

    return empty_files


##############################################################################
#
#   Function    : remove_empty_files
#   Input       : List of empty files, dry-run flag
#   Returns     : Number of deleted files (int)
#   Description : Previews or permanently removes eligible empty files.
#   Author      : Samarth Sandip Ghule
#
##############################################################################

def remove_empty_files(
    empty_files: list[str], dry_run: bool = True
) -> int:

    deleted_count = 0

    for path in empty_files:

        try:
            # Recheck file safety before deletion
            if (
                is_protected_file(path)
                or is_protected_directory(os.path.dirname(path))
                or os.path.islink(path)
                or not os.path.isfile(path)
                or os.path.getsize(path) != 0
            ):
                continue

            if dry_run:
                print(f"[DRY RUN] Would delete: {path}")
                continue

            os.remove(path)
            deleted_count += 1
            logging.info(f"Deleted: {path}")

        except OSError as error:
            logging.error(f"Unable to delete {path}: {error}")

    return deleted_count


##############################################################################
#
#   Function    : configure_logging
#   Input       : None
#   Returns     : None
#   Description : Configures the application log file.
#   Author      : Samarth Sandip Ghule
#
##############################################################################

def configure_logging() -> None:

    project_directory = os.path.dirname(os.path.abspath(__file__))
    log_directory = os.path.join(project_directory, "logs")

    os.makedirs(log_directory, exist_ok=True)

    logging.basicConfig(
        filename=os.path.join(log_directory, "empty_file_remover.log"),
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        encoding="utf-8",
    )


##############################################################################
#
#   Function    : run_scan
#   Input       : Directory path, dry-run flag
#   Returns     : None
#   Description : Executes scanning and displays the removal summary.
#   Author      : Samarth Sandip Ghule
#
##############################################################################

def run_scan(directory: str, dry_run: bool = True) -> None:

    if not validate_directory(directory):
        return

    mode = "DRY RUN" if dry_run else "DELETE"

    print("\n" + "=" * 60)
    print("EMPTY FILE REMOVER")
    print("=" * 60)
    print(f"Directory : {directory}")
    print(f"Mode      : {mode}")
    print("=" * 60)

    logging.info(f"Scan started: {directory} | Mode: {mode}")

    empty_files = find_empty_files(directory)
    deleted_count = remove_empty_files(empty_files, dry_run)

    print("\n" + "=" * 60)
    print("EXECUTION SUMMARY")
    print("=" * 60)
    print(f"Empty files detected : {len(empty_files)}")
    print(f"Files deleted        : {deleted_count}")
    print(f"Execution mode       : {mode}")
    print("=" * 60)

    logging.info(
        f"Scan completed | Detected: {len(empty_files)} | "
        f"Deleted: {deleted_count} | Mode: {mode}"
    )


##############################################################################
#
#   Function    : start_scheduler
#   Input       : Directory path, interval, dry-run flag
#   Returns     : None
#   Description : Executes directory scanning at regular intervals.
#   Author      : Samarth Sandip Ghule
#
##############################################################################

def start_scheduler(
    directory: str, interval: int, dry_run: bool = True
) -> None:

    if interval <= 0:
        raise ValueError("Interval must be greater than zero.")

    print(f"Scanning every {interval} minute(s).")
    print("Press Ctrl+C to stop the scheduler.")

    logging.info(f"Scheduler started | Interval: {interval} minute(s)")

    try:
        # Execute the first scan immediately
        run_scan(directory, dry_run)

        schedule.every(interval).minutes.do(
            run_scan, directory, dry_run
        )

        while True:
            schedule.run_pending()
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nScheduler stopped by the user.")
        logging.info("Scheduler stopped by the user.")

    finally:
        schedule.clear()


##############################################################################
#
#   Function    : parse_arguments
#   Input       : Command-line arguments
#   Returns     : Parsed arguments (argparse.Namespace)
#   Description : Defines and processes command-line arguments.
#   Author      : Samarth Sandip Ghule
#
##############################################################################

def parse_arguments() -> argparse.Namespace:

    parser = argparse.ArgumentParser(
        description="Detect and remove empty files from directories."
    )

    parser.add_argument(
        "directory",
        help="Path of the directory to scan."
    )

    parser.add_argument(
        "--delete",
        action="store_true",
        help="Permanently delete empty files."
    )

    parser.add_argument(
        "--interval",
        type=int,
        default=0,
        help="Scanning interval in minutes. Default: 0 (run once)."
    )

    args = parser.parse_args()

    if args.interval < 0:
        parser.error("Scheduling interval cannot be negative.")

    return args


##############################################################################
#
#   Function    : main
#   Input       : None
#   Returns     : None
#   Description : Controls the overall execution of the application.
#   Author      : Samarth Sandip Ghule
#
##############################################################################

def main() -> None:

    args = parse_arguments()

    if not validate_directory(args.directory):
        return

    configure_logging()

    directory = os.path.realpath(args.directory)
    dry_run = not args.delete

    logging.info("Empty File Remover application started.")

    if args.interval == 0:
        run_scan(directory, dry_run)
    else:
        start_scheduler(directory, args.interval, dry_run)

    logging.info("Empty File Remover application stopped.")


##############################################################################
#
#   Application Entry Point
#
##############################################################################

if __name__ == "__main__":
    main()