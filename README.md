# FITFORGE — Smart Gym Management System

A Python OOP + JSON file handling + Streamlit project.

## Features
- Member registration and member directory
- Trainer directory
- Membership plans and expiry status
- Attendance check-in records
- Payment records and revenue summary
- Workout plan records
- Dashboard overview

## Requirements
- Python 3.10+
- pip

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Data storage
Application records are stored as JSON files in `data/`. The `utils/file_handler.py`
module handles loading and saving. Back up the `data/` directory before deleting or
moving the project.

## OOP concepts demonstrated
- Encapsulation: model classes keep related attributes and behavior together.
- Inheritance: `Member` and `Trainer` inherit from `Person`.
- Polymorphism: subclasses provide their own `role` property.
- Abstraction/separation of concerns: services handle business operations while
  Streamlit handles presentation.
- Composition: services use the file handler to persist model data.

## Suggested team workflow
`main` = stable reviewed version; `development` = integration branch; each member
works on a personal feature branch and opens a Pull Request into `development`.

## Initial Scrum scope
1. Confirm team members and feature ownership.
2. Review the repository and branch naming convention.
3. Run the starter app on every member's computer.
4. Agree on acceptance criteria for each feature.
