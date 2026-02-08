---
id: 1
title: Update Constitution
stage: constitution
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: USER
command: sp.constitution
labels: [constitution,spec-driven-development,todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```text
You are tasked with building a full-stack Todo application using the following technology stack and specifications. This spec is designed for Claude Code + Spec-Kit Plus, running globally across all phases. All code must be in TypeScript for Next.js and React.js components. Implement a RESTful API with the specified endpoints, a responsive frontend interface, data storage in Neon Serverless PostgreSQL, and user authentication via Better Auth with JWT tokens.
Technology Stack

Frontend: Next.js 16+ (using App Router), shadcn/ui for UI components, Tailwind CSS for styling, React.js for components.
Backend: FastAPI (Python) for the API.
ORM: SQLModel for database interactions.
Database: Neon Serverless PostgreSQL.
Authentication: Better Auth configured to issue JWT tokens for user signup/signin.
Spec-Driven Tools: Use Claude Code + Spec-Kit Plus for generation, ensuring global application across all phases.
Language: TypeScript for all frontend code (Next.js and React.js); Python for backend.

Authentication Implementation

Use Better Auth for user signup and signin.
Enable JWT plugin in Better Auth to issue tokens upon login.
Frontend: Attach JWT token to every API request in the Authorization header (Bearer <token>).
Backend: Add middleware to verify JWT signature using a shared secret (set via environment variable BETTER_AUTH_SECRET in both frontend and backend).
Extract user ID from verified token and enforce it matches the {user_id} in API URLs.
All endpoints require a valid JWT; return 401 Unauthorized if missing or invalid.
Filter all data operations to the authenticated user's tasks only (user isolation).
Tokens expire after 7 days; no shared DB sessions needed.
Security: Stateless auth, automatic expiry, independent verification between frontend and backend.

API Endpoints (RESTful)
All endpoints are prefixed with /api/{user_id}/ and filtered by authenticated user ID. Task ownership is enforced on every operation.

GET /api/{user_id}/tasks: List all tasks for the user.
POST /api/{user_id}/tasks: Create a new task.
GET /api/{user_id}/tasks/{id}: Get details of a specific task.
PUT /api/{user_id}/tasks/{id}: Update a task.
DELETE /api/{user_id}/tasks/{id}: Delete a task.
PATCH /api/{user_id}/tasks/{id}/complete: Toggle task completion status.

Database Schema

Use SQLModel to define models.
Tables: Users (id, email, etc.), Tasks (id, user_id, title, description, completed, priority, tags, due_date, recurring_interval, etc.).
Store data in Neon Serverless PostgreSQL.
Ensure foreign key constraints for task-user ownership.

Todo App Feature Progression
Implement features in phases: Basic, Intermediate, Advanced.
Basic Level (Core Essentials)

Add Task: Create new todo items with title and description.
Delete Task: Remove tasks from the list.
Update Task: Modify existing task details (title, description).
View Task List: Display all tasks in a list view.
Mark as Complete: Toggle task completion status.

Intermediate Level (Organization & Usability)

Priorities & Tags/Categories: Assign priority levels (high/medium/low) or labels (e.g., work/home).
Search & Filter: Search by keyword; filter by status (completed/incomplete), priority, or date.
Sort Tasks: Reorder by due date, priority, or alphabetically.

Advanced Level (Intelligent Features)

Recurring Tasks: Auto-reschedule repeating tasks (e.g., "weekly meeting" – implement logic to create new instances on completion).
Due Dates & Time Reminders: Set deadlines with date/time pickers; implement browser notifications for reminders.

Frontend Interface

Build a responsive, mobile-first interface (fully mobile responsive).
Design: Glassmorphism (translucent, blurred backgrounds) + gradient design (e.g., subtle color gradients for cards and buttons).
Dark/Light mode toggle: Implement theme switching with local storage persistence.
Performance: Ensure lightning-fast loading (<1.5s FCP) – optimize with Next.js features like image optimization, code splitting, and server-side rendering.
Accessibility: 100% accessible with ARIA attributes, keyboard navigation, and semantic HTML.
Use shadcn/ui components for modals, buttons, inputs, etc.
Tailwind CSS for custom styling.

Deployment

Host on Vercel (Free Tier): Configure for both frontend and backend (use Vercel for Next.js; deploy FastAPI as a serverless function or via Vercel if supported, otherwise note alternatives).
Environment variables: Set BETTER_AUTH_SECRET, database connection strings, etc.

General Guidelines

Ensure end-to-end functionality: Frontend connects to backend via API with auth.
Error handling: Graceful errors, loading states, validation.
Testing: Include basic unit tests for key components and endpoints.
Code Structure: Monorepo if possible, with separate frontend and backend folders.
Global Phases: Apply Claude Code + Spec-Kit Plus for spec generation, code writing, testing, and refinement across all features.
```

## Response snapshot

Updated the project constitution file (.specify/memory/constitution.md) to reflect the requirements for the full-stack Todo application, including technology stack requirements, authentication implementation, API design standards, data management principles, UI/UX principles, testing standards, and development workflow.

## Outcome

- ✅ Impact: Updated constitution to align with Todo app specifications
- 🧪 Tests: No tests needed for constitution update
- 📁 Files: Updated .specify/memory/constitution.md with new principles and requirements
- 🔁 Next prompts: Ready to proceed with spec, plan, and implementation phases
- 🧠 Reflection: Constitution now properly defines the development principles for the Todo app project

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed with feature specification