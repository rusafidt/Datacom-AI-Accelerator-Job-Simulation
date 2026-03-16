# Task 2 Submission

## Objective

Translate an ambiguous "Kudos" feature request into an approved specification and a working prototype using a spec-driven process.

## Final Deliverables

- `SPECIFICATION.md`
- `app.py`
- `kudos_service.py`
- `test_kudos_service.py`

## Summary

The final prototype supports employee-to-employee kudos, a public feed of recent recognition, and an admin moderation flow for hiding or deleting inappropriate messages. The moderation requirement was explicitly added to the specification and implemented in the data model through the `is_visible` field.

## Verification

```powershell
cd "Task 2"
python -m unittest test_kudos_service.py
```
