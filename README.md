# TaskManagement

A full-featured task management system built in Python.

## Features
- Task creation, assignment, prioritization, and tracking
- Project organization with team members
- User authentication and role-based access
- Real-time notifications for task events
- Analytics and reporting dashboard
- Comment threads on tasks
- Due date tracking and overdue alerts
- Search across tasks and projects

## Structure
```
src/
├── models/        # Data models (Task, User, Project)
├── core/          # Database abstraction
├── services/      # Business logic
├── auth/          # Authentication & sessions
├── notifications/ # Event notification system
├── reports/       # Analytics & reports
├── api/           # API layer
└── utils/         # Validators, helpers
```

## Setup
```bash
pip install -r requirements.txt
python main.py
```
