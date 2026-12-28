# Python Automation & Automated Testing

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Testing-Pytest-0A9EDC?logo=pytest&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-94%20Passed-brightgreen)
![Platform](https://img.shields.io/badge/Developed%20on-macOS-black?logo=apple)
![Status](https://img.shields.io/badge/Status-Active%20Learning-blue)

A structured, hands-on Python learning repository focused on file automation,
command-line application development, task scheduling, automated testing
and data validation.

This repository documents my practical learning journey towards
Data Science, Artificial Intelligence, Machine Learning and
Software Development.

The learning approach combines fundamental concepts, practical
implementations, guided development, debugging, manual verification,
automated testing and real-world projects.

---

## Repository Highlights

| Metric | Details |
|---|---:|
| Learning Modules | 2 |
| Topic Folders | 17 |
| Python Files in This Repository | 69 |
| Practical Projects | 3 |
| Automated Testing Suite | 94 Passing Tests |
| Large-Scale File Detection Demo | 50,000 Files |
| Development Platform | macOS |

The duplicate file finder is maintained as a separate GitHub repository.

---

## Learning Objectives

- Automate repetitive file and directory operations.
- Develop command-line applications.
- Implement periodic task scheduling.
- Understand file checksums and content-based duplicate detection.
- Apply defensive programming and safe file handling.
- Implement application logging and exception handling.
- Write reusable and maintainable Python programs.
- Understand manual and automated testing.
- Develop unit and integration tests using unittest and pytest.
- Use fixtures, parameterization, mocking and test coverage.
- Develop reliable data validation and processing pipelines.

---

## Repository Structure

```text
Python-Automation/
│
├── 01_File_Automation/
│   ├── 01_Task_Scheduling/
│   ├── 02_Automation_Basics/
│   ├── 03_Directory_Automation/
│   ├── 04_File_Checksum/
│   ├── 05_Duplicate_File_Detection/
│   └── 06_File_Automation_Projects/
│       └── 01_Empty_File_Remover/
│
├── 02_Automated_Testing/
│   ├── 01_Testing_Fundamentals/
│   ├── 02_Assert/
│   ├── 03_Unittest/
│   ├── 04_Pytest/
│   ├── 05_Exception_Testing/
│   ├── 06_Fixtures/
│   ├── 07_Parameterization/
│   ├── 08_Mocking/
│   ├── 09_File_Testing/
│   ├── 10_Test_Coverage/
│   └── 11_Testing_Projects/
│       └── Student_Dataset_Validator/
│
├── .gitignore
└── README.md
```

---

# Module 01 — File Automation

This module covers the development of Python automation utilities,
starting with basic scheduling and progressing towards file management
applications and content-based duplicate detection.

## Topics Covered

| No. | Topic | Concepts |
|---|---|---|
| 01 | [Task Scheduling](01_File_Automation/01_Task_Scheduling/) | Date and time, periodic execution, scheduling tasks in seconds and minutes |
| 02 | [Automation Basics](01_File_Automation/02_Automation_Basics/) | Command-line arguments, `sys.argv`, argument validation, help and usage options, automation script structure |
| 03 | [Directory Automation](01_File_Automation/03_Directory_Automation/) | Directory validation, recursive traversal, file size calculation, scheduled scanning, timestamped logs |
| 04 | [File Checksum](01_File_Automation/04_File_Checksum/) | Hashing, MD5 checksums, binary file handling, buffered file reading |
| 05 | [Duplicate File Detection](01_File_Automation/05_Duplicate_File_Detection/) | Directory checksums, dictionary-based grouping, duplicate filtering and removal previews |
| 06 | [File Automation Projects](01_File_Automation/06_File_Automation_Projects/) | Practical automation applications, safety mechanisms, logging and documentation |

## Key Python Modules

- `os` — File and directory operations
- `sys` — Command-line arguments
- `time` — Execution delays and timestamps
- `datetime` — Date and time management
- `hashlib` — File hashing and checksums
- `argparse` — Structured command-line interfaces
- `pathlib` — Object-oriented filesystem paths
- `logging` — Application logs and error tracking
- `schedule` — Periodic task execution

The introductory checksum exercises use MD5 to demonstrate hashing
concepts. The standalone Duplicate File Finder uses SHA-256 and
additional content verification.

---

# Module 02 — Automated Testing

This module focuses on writing reliable software through automated
verification, reusable test cases and data validation.

The learning journey progresses from basic assertions to testing
complete data processing pipelines.

## Topics Covered

| No. | Topic | Concepts |
|---|---|---|
| 01 | [Testing Fundamentals](02_Automated_Testing/01_Testing_Fundamentals/) | Manual testing, automated testing, unit testing and integration testing |
| 02 | [Assertions](02_Automated_Testing/02_Assert/) | Assert statements, assertion messages, function result validation |
| 03 | [unittest Framework](02_Automated_Testing/03_Unittest/) | TestCase classes, assertion methods, setup, teardown and test execution |
| 04 | [Pytest Framework](02_Automated_Testing/04_Pytest/) | Test discovery, test functions, assertions and practical testing |
| 05 | [Exception Testing](02_Automated_Testing/05_Exception_Testing/) | `pytest.raises()`, built-in exceptions, custom exceptions and exception message validation |
| 06 | [Fixtures](02_Automated_Testing/06_Fixtures/) | Reusable test data, fixture scopes, setup and teardown, shared fixtures and `conftest.py` |
| 07 | [Parameterization](02_Automated_Testing/07_Parameterization/) | Multiple test inputs, boundary value testing, custom test IDs and invalid input testing |
| 08 | [Mocking](02_Automated_Testing/08_Mocking/) | Mock objects, return values, side effects, patching, monkeypatching, simulated model responses and failures |
| 09 | [File Testing](02_Automated_Testing/09_File_Testing/) | Temporary files, `tmp_path`, file creation, reading, deletion, missing files and CSV testing |
| 10 | [Test Coverage](02_Automated_Testing/10_Test_Coverage/) | Statement coverage, branch coverage and identification of untested code |
| 11 | [Testing Projects](02_Automated_Testing/11_Testing_Projects/) | Student Dataset Validator and comprehensive automated pipeline testing |

---

## Testing Techniques

### Unit Testing

Verify individual functions independently to ensure that they
produce the expected results.

### Integration Testing

Verify that multiple functions and components work correctly
when combined into a complete workflow.

### Exception Testing

Ensure that invalid inputs and unexpected conditions raise
appropriate exceptions.

### Fixtures

Reuse test data and resources while reducing repetitive setup code.

### Parameterization

Execute the same test function with multiple sets of inputs,
including valid, invalid and boundary values.

### Mocking and Patching

Replace actual dependencies with controlled simulated behavior.

The examples include simulated model responses, timeout handling
and environment variable manipulation.

### File Testing

Use isolated temporary directories to test filesystem operations
without modifying important application files.

### Test Coverage

Measure which statements and decision branches are executed
during automated testing.

---

# Practical Projects

## 1. Empty File Remover

A command-line Python application designed to detect and remove
eligible zero-byte files from directories and subdirectories.

### Features

- Recursive directory scanning.
- Zero-byte file detection.
- Dry-run mode enabled by default.
- Configurable periodic scheduling.
- Protected file and directory exclusion.
- Symbolic link protection.
- Directory and argument validation.
- Timestamped activity logging.
- Error handling and execution summaries.
- Graceful scheduler termination.

### Technologies

Python, os, argparse, logging, schedule and time.

### Project Documentation

[View Empty File Remover](01_File_Automation/06_File_Automation_Projects/01_Empty_File_Remover/)

> Important: The application permanently deletes eligible files
> when deletion mode is explicitly enabled. Always review the dry-run
> output and use a dedicated testing directory before enabling deletion.

---

## 2. Duplicate File Finder & Storage Optimizer

A standalone Python desktop and command-line application that identifies
identical files, estimates potential storage savings and moves
user-selected redundant copies to the operating system's Trash.

### Features

- Recursive file discovery.
- File size-based candidate grouping.
- SHA-256 content hashing.
- Buffered file reading.
- Final content comparison.
- Duplicate group identification.
- Potential storage savings calculation.
- PySide6 graphical user interface.
- Command-line interface.
- Background worker threads.
- Daily scheduled scanning.
- Dry-run removal preview.
- Retained-copy safety protection.
- Trash-based file removal.
- Automatic rescanning.
- Application logging.
- Automated testing using pytest.

### Large-Scale Verification

The application was manually verified using a synthetic dataset
containing 50,000 files.

| Metric | Observed Result |
|---|---:|
| Files Scanned | 50,000 |
| Duplicate Groups | 12,500 |
| Redundant Copies | 25,000 |
| Potential Logical Storage Savings | 97.66 MiB |
| Automated Tests in Standalone Project | 13 Passed |

![Duplicate File Finder — 50,000 File Scan](https://raw.githubusercontent.com/samarth-ghule2006/duplicate-file-finder/main/docs/images/large_dataset_scan.png)

The results represent a specific synthetic workload rather than
a guaranteed performance benchmark for all datasets.

Scheduled scanning requires the application to remain running.

### Standalone Repository

[View Duplicate File Finder & Storage Optimizer](https://github.com/samarth-ghule2006/duplicate-file-finder)

---

## 3. Student Dataset Validator

A Python data validation and processing pipeline designed to validate
student records from CSV files, reject invalid records, calculate
statistical summaries and generate structured JSON reports.

The project demonstrates how automated testing can be applied
to data processing workflows.

### Pipeline Architecture

```mermaid
flowchart TD
    A[Student CSV Dataset] --> B[Validate Required Columns]
    B --> C[Normalize Records]
    C --> D{Is Record Valid?}
    D -->|Yes| E[Store Valid Record]
    D -->|No| F[Count Rejected Record]
    E --> G[Generate Statistical Summary]
    F --> G
    G --> H[Generate JSON Report]
```

### Features

- CSV file reading.
- Required column validation.
- Missing value detection.
- Student name normalization.
- Integer marks validation.
- Boundary validation between 0 and 100.
- Invalid record rejection.
- Average marks calculation.
- Passed and failed student calculation.
- JSON report generation.
- Command-line interface.

### Project Structure

```text
Student_Dataset_Validator/
│
├── student_pipeline.py
├── run_pipeline.py
├── sample_students.csv
├── conftest.py
├── test_student_validation.py
├── test_student_pipeline.py
└── test_student_mocking.py
```

### Sample Input

```csv
name,marks
Samarth,80
Rahul,30
Amit,100
,50
Riya,101
Kunal,abc
Neha,
```

### Generated JSON Report

```json
{
    "total_records": 7,
    "valid_records": 3,
    "rejected_records": 4,
    "average_marks": 70.0,
    "passed_students": 2,
    "failed_students": 1
}
```

A student is classified as passed when their valid marks
are greater than or equal to 40.

### Automated Testing

The project includes 17 collected automated test cases covering:

- Valid student records.
- Invalid student records.
- Boundary values.
- Missing names and marks.
- Invalid data types.
- Missing input files.
- Missing CSV headers.
- Empty datasets.
- Statistical calculations.
- Complete pipeline execution.
- JSON report verification.
- Mocked report writing.
- Simulated report writing failures.

### Project Source

[View Student Dataset Validator](02_Automated_Testing/11_Testing_Projects/Student_Dataset_Validator/)

---

# Automated Testing Results

The combined automated testing suite was executed using pytest
on the development machine.

| Metric | Result |
|---|---:|
| Total Collected Tests | 94 |
| Passed Tests | 94 |
| Failed Tests | 0 |
| Test Pass Rate | 100% |
| Observed Execution Time | 0.05 seconds |

```text
======================= test session starts =======================

Testing examples and data validation pipeline completed successfully.

======================= 94 passed in 0.05s ========================
```

These results describe the recorded local test execution.

Execution time may vary depending on the environment.

A 100% test pass rate does not imply 100% code coverage or guarantee
the absence of software defects.

The standalone Duplicate File Finder has its own separate
13-test automated suite.

---

# Technology Stack

## Programming Language

- Python

## Python Standard Library

- os
- sys
- time
- datetime
- hashlib
- argparse
- pathlib
- logging
- csv
- json
- unittest
- unittest.mock

## External Libraries

- schedule
- pytest
- pytest-cov

## Standalone Desktop Project

- PySide6
- Send2Trash
- Qt Style Sheets (QSS)

## Development Tools

- Visual Studio Code
- Git
- GitHub
- macOS Terminal
- Python Virtual Environments
- pip

---

# Installation and Setup

## 1. Clone the Repository

```bash
git clone https://github.com/samarth-ghule2006/Python-Automation.git
```

## 2. Navigate to the Repository

```bash
cd Python-Automation
```

## 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

## 4. Activate the Virtual Environment

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

## 5. Install Learning Dependencies

```bash
python -m pip install schedule pytest pytest-cov
```

The examples were developed and tested primarily on macOS using
Python 3.14. Cross-platform compatibility has not been fully verified.

Additional project-specific dependencies are described in the
respective project documentation.

---

# Running Python Programs

Navigate to the appropriate topic folder and execute
the required Python script.

For example:

```bash
cd 01_File_Automation/01_Task_Scheduling

python current_time.py
```

Some automation examples require command-line arguments,
sample files or directories. Review the individual program
before executing it.

Use disposable directories when experimenting with
file deletion and scheduled cleanup.

---

# Running Automated Tests

Execute the following commands from the repository root.

## Run the Complete Automated Testing Suite

```bash
python -m pytest 02_Automated_Testing/ -v
```

## Run Tests in Quiet Mode

```bash
python -m pytest 02_Automated_Testing/ -q
```

## Run Fixture Tests

```bash
python -m pytest 02_Automated_Testing/06_Fixtures/ -v
```

## Run Parameterization Tests

```bash
python -m pytest 02_Automated_Testing/07_Parameterization/ -v
```

## Run Mocking Tests

```bash
python -m pytest 02_Automated_Testing/08_Mocking/ -v
```

## Run Standalone unittest Examples

```bash
python 02_Automated_Testing/03_Unittest/unittest_basic.py
```

The standalone learning scripts that do not follow pytest's
default discovery naming conventions can be executed separately.

---

# Running the Student Dataset Validator

From the repository root:

```bash
cd 02_Automated_Testing/11_Testing_Projects/Student_Dataset_Validator
```

Execute the data processing pipeline:

```bash
python run_pipeline.py sample_students.csv report.json
```

View the generated report:

```bash
cat report.json
```

Run the project-specific automated tests:

```bash
python -m pytest -v
```

Generate statement coverage and branch coverage reports:

```bash
python -m pytest --cov=student_pipeline --cov-branch --cov-report=term-missing
```

---

# Development Practices

Throughout this learning repository, the following practices
have been explored and applied:

- Modular programming.
- Separation of responsibilities.
- Reusable functions.
- Input validation.
- Exception handling.
- Defensive programming.
- Safe filesystem operations.
- Dry-run verification.
- Application logging.
- Virtual environment management.
- Dependency management.
- Automated regression testing.
- Boundary value testing.
- Test isolation.
- Mocking external dependencies.
- Statement and branch coverage.
- Git version control.
- Technical documentation.

Generated files, logs, virtual environments, test reports,
coverage data and Python caches are excluded from version control
where configured through `.gitignore`.

---

# Relevance to Data Science and Artificial Intelligence

Python automation and automated testing provide important
foundations for building reliable data-driven applications.

The concepts explored in this repository can be applied to:

## Data Science

- Automated dataset processing.
- Data cleaning and validation.
- CSV and JSON processing.
- Missing value detection.
- Data pipeline testing.
- Automated report generation.

## Machine Learning

- Input feature validation.
- Data preprocessing verification.
- Model prediction testing.
- Model service simulation.
- Regression testing.
- Reproducible workflows.

## Artificial Intelligence and Generative AI

- LLM application testing.
- Mocking external API responses.
- Testing model service failures.
- Environment configuration testing.
- RAG pipeline validation.
- AI agent workflow testing.

These are future application areas rather than claims that
complete AI or machine learning systems have already been
implemented in this repository.

---

# Learning Roadmap

- [x] Python Task Scheduling
- [x] Automation Fundamentals
- [x] Directory Automation
- [x] File Checksums and Hashing
- [x] Duplicate File Detection
- [x] File Automation Projects
- [x] Testing Fundamentals
- [x] Assertions
- [x] unittest Framework
- [x] Pytest Framework
- [x] Exception Testing
- [x] Fixtures
- [x] Parameterization
- [x] Mocking and Patching
- [x] File and CSV Testing
- [x] Test Coverage
- [x] Data Validation Testing Project

Further learning will focus on applying these foundations
to Data Science, Machine Learning and AI applications.

---

# Related Repositories

- [Python Automation](https://github.com/samarth-ghule2006/Python-Automation)
- [Duplicate File Finder & Storage Optimizer](https://github.com/samarth-ghule2006/duplicate-file-finder)

---

# Author

## Samarth Sandip Ghule

Engineering Student | AI/ML & Data Science |
Generative AI | Software Development

Building practical programming skills through structured learning,
AI-assisted development, hands-on implementation, debugging,
testing and real-world projects.

- GitHub: [samarth-ghule2006](https://github.com/samarth-ghule2006)
- LinkedIn: [Samarth Ghule](https://www.linkedin.com/in/samarth-ghule/)

---

*Learn the fundamentals. Apply them through projects.
Build reliable systems through testing.*