# sayfile

A local Python file organizer that helps organize messy directories by categorizing files, detecting duplicates, and moving files into organized folders.

## Features

- **File Scanning** - Scans files in a selected directory.
- **File Classification** - Categorizes files based on their extensions.
- **Duplicate Detection** - Identifies duplicate files using file size and SHA-256 hashing.
- **Custom Destinations** - Allows users to choose destination folders for categorized files.
- **Duplicate Handling** - Supports keeping, deleting, or quarantining duplicate files.
- **Preview System** - Displays planned operations before executing them.
- **Execution Reports** - Reports successful operations and errors.

## Technologies

- Python 3.12
- pathlib
- hashlib
- shutil
- dataclasses

Uses Python's standard library. No external packages are required.

## Project Structure

```text
sayfile/
├── main.py
├── scanner.py
├── classifier.py
├── comparer.py
├── planner.py
├── preview.py
├── executor.py
└── reporter.py
```

| Module          | Responsibility                                   |
| --------------- | ------------------------------------------------ |
| `main.py`       | Coordinates the application workflow.            |
| `scanner.py`    | Scans directories and collects file information. |
| `classifier.py` | Classifies files based on their extensions.      |
| `comparer.py`   | Detects duplicate files.                         |
| `planner.py`    | Generates a plan of file operations.             |
| `preview.py`    | Displays planned operations before execution.    |
| `executor.py`   | Executes approved file operations.               |
| `reporter.py`   | Generates execution reports.                     |

## Installation

1. Clone the repository:

```bash
git clone https://github.com/k1msajjang/sayfile.git
```

2. Navigate into the project directory:

```bash
cd sayfile
```

3. Run the application:

```bash
python main.py
```

## How It Works

1. Select the directory you want to organize.
2. sayfile scans and collects information about its files.
3. Files are classified into categories.
4. Duplicate files are identified.
5. Choose your organization preferences and destination folders.
6. Review the generated operation plan.
7. Approve the plan to execute the operations.
8. Review the execution report.

## Notes

- sayfile currently scans files in the selected directory without recursively scanning subdirectories.
- Review the preview carefully before approving operations.
- Deleting duplicate files permanently removes them. Use quarantine if you want to retain duplicates instead.

## License

MIT License
