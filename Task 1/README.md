# Task 1: Legacy Data Processing Debugging

## Overview

This task focuses on diagnosing and fixing a bug in a legacy Python data-processing script. The original script intermittently failed during customer-data export and lacked regression coverage.

## Deliverables

- `Given/`: Original files provided for the task
- `Fixed/process_data.py`: Corrected implementation
- `Fixed/TEST_CASES.py`: Regression and behavior tests
- `Fixed/DEBUG_LOG.md`: Debugging process and rationale
- `submission.md`: Short submission summary

## What Changed

- Reproduced the export bug with a failing unit test.
- Fixed the export path so empty customer data fails safely.
- Renamed the export parameter from `format` to `export_format`.
- Confirmed the fix with automated tests.

## Run

From the repository root:

```powershell
python -m unittest "Task 1\Fixed\TEST_CASES.py"
```

Or from inside `Task 1\Fixed`:

```powershell
python -m unittest TEST_CASES.py
```
