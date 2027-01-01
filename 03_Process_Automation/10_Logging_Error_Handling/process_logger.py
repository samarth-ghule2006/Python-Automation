import logging
import subprocess
import sys
import time

from pathlib import Path
from logging.handlers import RotatingFileHandler


logger = logging.getLogger(__name__)


def setup_logger():

    log_directory = Path(__file__).resolve().parent / "logs"

    log_directory.mkdir(exist_ok=True)

    log_file = log_directory / "process.log"

    logging.basicConfig(

        level=logging.INFO,

        format="%(asctime)s | %(levelname)s | %(message)s",

        handlers=[

            RotatingFileHandler(
                log_file,
                maxBytes=1024 * 1024,
                backupCount=3,
                encoding="utf-8"
            ),

            logging.StreamHandler()
        ]
    )


def execute_process(command, task_name, timeout=5):

    logger.info("Started: %s", task_name)

    start_time = time.perf_counter()

    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True,
            timeout=timeout
        )

        logger.info("Output: %s", result.stdout.strip())

        logger.info("Return Code: %s", result.returncode)

        logger.info("Completed: %s", task_name)

        return True

    except subprocess.CalledProcessError as error:

        logger.error("Process Failed: %s", task_name)

        logger.error("Return Code: %s", error.returncode)

        logger.error("Error Output: %s", error.stderr)

    except subprocess.TimeoutExpired:

        logger.error("Process Timed Out: %s", task_name)

    except FileNotFoundError:

        logger.error("Executable Not Found: %s", task_name)

    except OSError:

        logger.exception("Unable to execute: %s", task_name)

    finally:

        elapsed_time = time.perf_counter() - start_time

        logger.info("Execution Time: %.4f seconds", elapsed_time)

    return False


def main():

    setup_logger()

    execute_process(
        [sys.executable, "-c", "print('Hello Samarth')"],
        "Successful Process"
    )

    execute_process(
        [sys.executable, "-c", "raise ValueError('Test Error')"],
        "Failed Process"
    )

    execute_process(
        [sys.executable, "-c", "import time; time.sleep(10)"],
        "Timeout Process",
        timeout=2
    )


if __name__ == "__main__":
    main()