---
id: 2
title: Fullstack Todo App Spec
stage: spec
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: fullstack-todo-app
branch: 1-fullstack-todo-app
user: USER
command: sp.specify
labels: [specification,todo-app,fullstack,authentication]
links:
  spec: specs/1-fullstack-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-fullstack-todo-app/spec.md
 - specs/1-fullstack-todo-app/checklists/requirements.md
tests:
 - none
---

## Prompt

```text
Full-Stack Todo Application
Project Overview
Develop a comprehensive full-stack Todo application following the guidelines established in the project constitution. This specification details the components, features, integrations, and requirements for implementation using Claude Code and Spec-Kit Plus across all phases. Ensure all code adheres to TypeScript for frontend (Next.js and React.js), Python for backend, with global application of spec-driven development.
Technology Stack Specification

Frontend:
Next.js 16+ with App Router for server-side rendering and routing.
shadcn/ui for reusable UI components (e.g., buttons, modals, inputs).
Tailwind CSS for styling, emphasizing utility-first classes.
React.js for building interactive components.

Backend:
FastAPI for creating RESTful APIs.

ORM and Database:
SQLModel for defining models and handling database interactions.
Neon Serverless PostgreSQL as the database, with connection via environment variables.

Authentication:
Better Auth for user signup and signin, configured with JWT plugin.

Tools:
Claude Code + Spec-Kit Plus for spec-driven code generation, applied globally in constitution, specification, clarification, planning, and implementation phases.


Database Schema Specification

Users Table:
id: UUID (primary key)
email: String (unique)
password_hash: String
created_at: DateTime

Tasks Table:
id: UUID (primary key)
user_id: UUID (foreign key to Users.id)
title: String
description: Text (optional)
completed: Boolean (default: false)
priority: Enum ('high', 'medium', 'low') (optional)
tags: Array of Strings (optional)
due_date: DateTime (optional)
recurring_interval: String (e.g., 'daily', 'weekly', 'monthly') (optional)
created_at: DateTime
updated_at: DateTime

Use SQLModel to define these models with relationships and constraints.
Implement migrations if necessary, but leverage Neon's serverless features for scalability.

Authentication Specification

Signup/Signin:
Endpoints: POST /auth/signup, POST /auth/signin (handled by Better Auth).
On successful login, issue JWT token with user claims (id, email).

JWT Configuration:
Enable JWT plugin in Better Auth.
Shared secret: Environment variable BETTER_AUTH_SECRET.
Token expiry: 7 days.
Frontend: Store token in localStorage or cookies, attach to API requests via Authorization: Bearer <token>.

Backend Middleware:
Use FastAPI dependency to verify JWT on every protected route.
Extract user_id from token, validate against {user_id} in URL.
Return 401 if token missing/invalid/expired.

User Isolation:
All task operations filter by authenticated user_id.
No access to other users' data.


RESTful API Endpoints Specification
All endpoints under /api/{user_id}/, require JWT auth, enforce ownership.

GET /api/{user_id}/tasks:
Query params: filter (status, priority, date), search (keyword), sort (due_date, priority, alphabetical).
Response: JSON array of tasks.

POST /api/{user_id}/tasks:
Body: {title, description, priority, tags, due_date, recurring_interval}
Create task with user_id from token.
Response: Created task JSON, 201 status.

GET /api/{user_id}/tasks/{id}:
Response: Task details JSON.

PUT /api/{user_id}/tasks/{id}:
Body: Updated fields.
Update only if task belongs to user.
Response: Updated task JSON.

DELETE /api/{user_id}/tasks/{id}:
Delete if owned by user.
Response: 204 No Content.

PATCH /api/{user_id}/tasks/{id}/complete:
Body: {completed: boolean}
Toggle completion, handle recurring if applicable.
Response: Updated task JSON.


Feature Progression Specification
Implement in phases, ensuring each builds on the previous.
Basic Level (Core Essentials)

Add Task: Form with title, description; POST to API.
Delete Task: Button to DELETE.
Update Task: Edit form/modal; PUT to API.
View Task List: List component displaying tasks from GET.
Mark as Complete: Checkbox/button; PATCH to API.

Intermediate Level (Organization & Usability)

Priorities & Tags/Categories: Select/dropdown for priority, multi-select for tags; store in DB.
Search & Filter: Input for keyword search, dropdowns for filters; query params in API GET.
Sort Tasks: Buttons/dropdown for sorting; query params in API.

Advanced Level (Intelligent Features)

Recurring Tasks: On completion, create new task instance based on interval (backend logic in PATCH).
Due Dates & Time Reminders: Date picker in form; browser notifications using Notification API (request permission, schedule).

Frontend Interface Specification

Responsive Design: Mobile-first, using Tailwind responsive classes (sm, md, lg breakpoints).
Design Aesthetics: Glassmorphism (backdrop-blur, bg-opacity) + gradients (bg-gradient-to-r).
Theme Toggle: Dark/Light mode using Tailwind dark: prefix, toggle button with localStorage persistence.
Performance: <1.5s FCP via Next.js optimizations (static generation where possible, image optimization, lazy loading).
Accessibility: ARIA labels/roles, keyboard nav (focus states, tab order), semantic elements.
Components:
TaskList: Responsive grid/list.
TaskForm: Modal for add/edit.
Auth Pages: Signup/Signin forms.
Use shadcn/ui for consistency.


Deployment Specification

Hosting: Vercel Free Tier.
Frontend: Deploy Next.js app.
Backend: Deploy FastAPI as Vercel Serverless Functions (use vercel.json for routing).

Environment Variables: BETTER_AUTH_SECRET, DATABASE_URL (Neon connection string).
CI/CD: Use Vercel Git integration for auto-deploys.

Additional Requirements

Error Handling: Client-side validation, API error responses (400, 404, etc.), loading spinners.
Testing: Unit tests for API endpoints (pytest), component tests (React Testing Library).
Code Structure: Monorepo with /frontend, /backend folders.
Workflow Integration: Use Spec-Kit Plus for this spec; proceed to /sp.clarify for refinements, then planning and implementation.
```

## Response snapshot

Created a comprehensive specification for the Full-Stack Todo Application with user scenarios, functional requirements, and success criteria. The specification includes three priority levels of user stories covering basic task management, organization features, and advanced functionality. All requirements are testable and success criteria are measurable and technology-agnostic.

## Outcome

- ✅ Impact: Created complete specification for todo app following spec-driven development principles
- 🧪 Tests: No tests needed for specification creation
- 📁 Files: Created spec.md and requirements checklist in specs/1-fullstack-todo-app/
- 🔁 Next prompts: Ready to proceed with planning phase using /sp.plan
- 🧠 Reflection: Specification covers all required functionality from basic to advanced features

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): All validation checks passed
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed with feature planning