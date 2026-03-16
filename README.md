<p align="center">
  <img src="https://cdn-assets.theforage.com/images/meta-image-homepage.png" alt="Forage" width="520" />
</p>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/b/bd/Datacom_logo.jpg" alt="Datacom" width="180" />
</p>

# Datacom x Forage AI Accelerator Job Simulation

This repository contains my completed work for the Datacom x Forage AI Accelerator Job Simulation.

The simulation is designed to mirror the type of work a graduate developer or AI-enabled engineer might handle in a real business environment. Instead of focusing on one narrow coding exercise, it moves across three practical areas:

- debugging and improving a legacy Python workflow
- transforming an ambiguous product idea into a spec-driven prototype
- designing an agentic AI solution for a real business process

The result is a small portfolio of task-based deliverables that demonstrate technical problem solving, structured implementation, and business-focused AI design.

This repository contains my implementation work and submission materials for the simulation. Datacom, Forage, and any original task framing or brand assets remain the property of their respective owners.

## Certificate

- Forage Completion Certificate (PDF): [View Certificate](./Ceritificate/Datacom_AI_Accelerator_Certificate.pdf)

## What This Repository Contains

- `Task 1/`
  - Legacy Python debugging task
  - Original files, fixed implementation, tests, and debug log
- `Task 2/`
  - Kudos system prototype
  - Approved specification, Python app, service layer, and tests
- `Task 3/`
  - Business automation proposal for `OrderBot`
  - Final 3-slide PowerPoint presentation and supporting source files
- `requirements.txt`
  - Dependency used for generating the Task 3 PowerPoint

## Repository Structure

- `Task 1/`
  - [`README.md`](./Task%201/README.md)
  - [`submission.md`](./Task%201/submission.md)
  - `Given/`
  - `Fixed/`
- `Task 2/`
  - [`README.md`](./Task%202/README.md)
  - [`SPECIFICATION.md`](./Task%202/SPECIFICATION.md)
  - [`submission.md`](./Task%202/submission.md)
  - [`app.py`](./Task%202/app.py)
  - [`kudos_service.py`](./Task%202/kudos_service.py)
  - [`test_kudos_service.py`](./Task%202/test_kudos_service.py)
- `Task 3/`
  - [`README.md`](./Task%203/README.md)
  - [`submission.md`](./Task%203/submission.md)
  - [`Task3_OrderBot_Presentation.pptx`](./Task%203/Task3_OrderBot_Presentation.pptx)
  - [`PRESENTATION.md`](./Task%203/PRESENTATION.md)
  - [`generate_presentation.py`](./Task%203/generate_presentation.py)

## Task 1: Legacy Script Debugging

Task 1 focuses on investigating and fixing a failure in a nightly customer data processing script.

- Fixed script: [`Task 1/Fixed/process_data.py`](./Task%201/Fixed/process_data.py)
- Tests: [`Task 1/Fixed/TEST_CASES.py`](./Task%201/Fixed/TEST_CASES.py)
- Debug log: [`Task 1/Fixed/DEBUG_LOG.md`](./Task%201/Fixed/DEBUG_LOG.md)
- Original provided files: [`Task 1/Given/`](./Task%201/Given)

### Run Task 1 Tests

```powershell
python -m unittest "Task 1\Fixed\TEST_CASES.py"
```

## Task 2: Kudos System Prototype

Task 2 applies a spec-driven development process to turn an ambiguous feature request into a working internal web app prototype.

- Specification: [`Task 2/SPECIFICATION.md`](./Task%202/SPECIFICATION.md)
- App entry point: [`Task 2/app.py`](./Task%202/app.py)
- Service layer: [`Task 2/kudos_service.py`](./Task%202/kudos_service.py)
- Tests: [`Task 2/test_kudos_service.py`](./Task%202/test_kudos_service.py)

### Run Task 2 App

```powershell
cd "Task 2"
python app.py
```

Open in browser:

- Dashboard: `http://127.0.0.1:8000/`
- Admin moderation: `http://127.0.0.1:8000/admin`

### Run Task 2 Tests

```powershell
cd "Task 2"
python -m unittest test_kudos_service.py
```

## Task 3: OrderBot Business Automation Proposal

Task 3 is a business-facing presentation that analyzes a manual hardware-order workflow and proposes an agentic AI automation solution called `OrderBot`.

- Final presentation: [`Task 3/Task3_OrderBot_Presentation.pptx`](./Task%203/Task3_OrderBot_Presentation.pptx)
- Slide content: [`Task 3/PRESENTATION.md`](./Task%203/PRESENTATION.md)
- Generator script: [`Task 3/generate_presentation.py`](./Task%203/generate_presentation.py)

### Regenerate The Presentation

```powershell
cd "Task 3"
python generate_presentation.py
```

## Setup

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

## Verification Summary

- Task 1 test suite passes
- Task 2 test suite passes
- Task 3 PowerPoint is generated and verified as a 3-slide presentation

## GitHub Push

```powershell
git add .
git commit -m "Complete Datacom AI Accelerator job simulation"
git branch -M main
git remote add origin https://github.com/rusafidt/Datacom-AI-Accelerator-Job-Simulation
git push -u origin main
```

## License

This repository is licensed under the [MIT License](./LICENSE).
