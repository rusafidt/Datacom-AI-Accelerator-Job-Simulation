# Task 1 Submission

## Objective

Investigate, fix, and document a failure in the nightly `process_data.py` workflow.

## Final Deliverables

- `Fixed/process_data.py`
- `Fixed/TEST_CASES.py`
- `Fixed/DEBUG_LOG.md`

## Summary

The export logic in the original script handled empty customer state incorrectly and could report success even when no valid customer data had been loaded. The fix adds an explicit guard clause, keeps file creation inside valid export paths, and improves readability by renaming the `format` parameter to `export_format`.

Regression coverage was added to reproduce the bug and confirm the corrected behavior.

## Verification

```powershell
python -m unittest "Task 1\Fixed\TEST_CASES.py"
```
