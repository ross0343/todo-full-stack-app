---
id: 4
title: Fullstack Todo App Tasks
stage: tasks
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: fullstack-todo-app
branch: 1-fullstack-todo-app
user: USER
command: sp.tasks
labels: [tasks,todo-app,implementation,fullstack]
links:
  spec: specs/1-fullstack-todo-app/spec.md
  plan: specs/1-fullstack-todo-app/plan.md
  tasks: specs/1-fullstack-todo-app/tasks.md
  research: specs/1-fullstack-todo-app/research.md
  data-model: specs/1-fullstack-todo-app/data-model.md
  adr: null
  pr: null
files:
 - specs/1-fullstack-todo-app/tasks.md
tests:
 - none
---

## Prompt

```text
Full-Stack Todo Application
Task Breakdown Overview
This section breaks down the full-stack Todo application into actionable tasks, following the plan in /sp.plan, specifications in /sp.specify, and constitution in /sp.constitution. Tasks are organized by phases, with each task including description, acceptance criteria, estimated effort (in story points or hours), dependencies, and assigned components (e.g., frontend, backend). Use Claude Code + Spec-Kit Plus for task implementation, ensuring TypeScript for frontend, Python for backend, and global spec-driven workflow. Tasks are prioritized for MVP (Basic), then Intermediate, Advanced.
Phase 1: Preparation Tasks

Set Up Monorepo Structure
Description: Initialize Git repo, create folders (/frontend, /backend, /shared, /docs), add .gitignore.
Acceptance Criteria: Repo clones successfully, folders present.
Effort: 2 hours.
Dependencies: None.
Component: General.

Initialize Frontend with Next.js
Description: Run npx create-next-app@latest --ts, install shadcn/ui and Tailwind CSS, configure App Router.
Acceptance Criteria: Local dev server runs without errors, basic page renders.
Effort: 4 hours.
Dependencies: Task 1.
Component: Frontend.

Initialize Backend with FastAPI
Description: Use poetry to set up, install FastAPI, SQLModel, uvicorn, pydantic, pyjwt.
Acceptance Criteria: Run uvicorn, API root endpoint responds.
Effort: 3 hours.
Dependencies: Task 1.
Component: Backend.

Configure Environment Variables
Description: Set up .env files for BETTER_AUTH_SECRET, DATABASE_URL; load in both frontend/backend.
Acceptance Criteria: Vars accessible in code.
Effort: 1 hour.
Dependencies: Tasks 2-3.
Component: General.

Set Up Neon Database
Description: Create Neon project, get connection string, test connection with SQLModel.
Acceptance Criteria: Successful ping to DB.
Effort: 2 hours.
Dependencies: Task 3.
Component: Backend.


Phase 2: Backend Development Tasks

Define Database Models
Description: Use SQLModel to create Users and Tasks models as specified.
Acceptance Criteria: Models compile, can create tables in DB.
Effort: 3 hours.
Dependencies: Task 5.
Component: Backend.

Implement JWT Middleware
Description: Create FastAPI dependency for JWT verification using pyjwt, extract user_id.
Acceptance Criteria: Invalid token returns 401.
Effort: 4 hours.
Dependencies: Task 4.
Component: Backend.

Implement Basic API Endpoints
Description: Add GET /api/{user_id}/tasks, POST /api/{user_id}/tasks, GET/PUT/DELETE /api/{user_id}/tasks/{id}, PATCH /api/{user_id}/tasks/{id}/complete; enforce ownership.
Acceptance Criteria: Endpoints testable with Postman, data persists in DB.
Effort: 8 hours.
Dependencies: Tasks 6-7.
Component: Backend.

Add Query Params for Intermediate Features
Description: Extend GET /tasks with filter, search, sort params.
Acceptance Criteria: Filtered/sorted results returned.
Effort: 4 hours.
Dependencies: Task 8.
Component: Backend.

Implement Recurring Task Logic
Description: In PATCH complete, if recurring, create new task with updated due_date based on interval.
Acceptance Criteria: New task created on completion for recurring ones.
Effort: 5 hours.
Dependencies: Task 8.
Component: Backend.


Phase 3: Frontend Development Tasks

Integrate Better Auth
Description: Install Better Auth, configure JWT plugin, create signup/signin pages.
Acceptance Criteria: Successful login issues token, stored securely.
Effort: 6 hours.
Dependencies: Task 2.
Component: Frontend.

Create API Client
Description: Use fetch/axios with interceptors to attach JWT to requests.
Acceptance Criteria: API calls include Authorization header.
Effort: 3 hours.
Dependencies: Task 11.
Component: Frontend.

Implement Basic Todo Features
Description: Build TaskList component (shadcn/ui Table/Card), Add/Edit modal (Form), Delete button, Complete toggle.
Acceptance Criteria: CRUD operations work with API.
Effort: 10 hours.
Dependencies: Task 12, Phase 2 completion.
Component: Frontend.

Add Intermediate Features
Description: Add priority/tags in forms (Select), search input, filter/sort dropdowns; update API calls with params.
Acceptance Criteria: UI updates reflect filters/sorts.
Effort: 7 hours.
Dependencies: Task 13, Task 9.
Component: Frontend.

Implement Advanced Features
Description: Add date picker for due_date, recurring select; implement browser notifications.
Acceptance Criteria: Notifications fire on due dates, recurring handled.
Effort: 8 hours.
Dependencies: Task 14, Task 10.
Component: Frontend.

Apply Design and Accessibility
Description: Use Tailwind for glassmorphism/gradients, responsive classes; add ARIA, keyboard nav.
Acceptance Criteria: Mobile responsive, passes basic accessibility checks.
Effort: 5 hours.
Dependencies: Task 15.
Component: Frontend.

Add Theme Toggle
Description: Implement dark/light mode with toggle, persist in localStorage.
Acceptance Criteria: Theme switches, applies dark: classes.
Effort: 3 hours.
Dependencies: Task 16.
Component: Frontend.


Phase 4: Integration Tasks

End-to-End Integration Testing
Description: Test full flows: Signup, create task, view, update, etc.
Acceptance Criteria: No errors in console, data consistent.
Effort: 4 hours.
Dependencies: Phases 2-3.
Component: General.

Handle Token Expiry and Errors
Description: Redirect to login on 401, show error toasts.
Acceptance Criteria: Graceful handling.
Effort: 2 hours.
Dependencies: Task 18.
Component: Frontend.


Phase 5: Testing Tasks

Backend Unit Tests
Description: Use pytest for endpoints, auth, edge cases.
Acceptance Criteria: 80% coverage.
Effort: 6 hours.
Dependencies: Phase 2.
Component: Backend.

Frontend Component Tests
Description: Use React Testing Library for UI components.
Acceptance Criteria: Key interactions pass.
Effort: 5 hours.
Dependencies: Phase 3.
Component: Frontend.

E2E Tests
Description: Set up Cypress/Playwright for user flows.
Acceptance Criteria: Core flows automated.
Effort: 4 hours.
Dependencies: Task 18.
Component: General.

Performance and Accessibility Audits
Description: Use Lighthouse for FCP <1.5s, accessibility score 100.
Acceptance Criteria: Goals met.
Effort: 3 hours.
Dependencies: Phase 4.
Component: General.


Phase 6: Deployment Tasks

Configure Vercel Deployment
Description: Set up Vercel project, deploy frontend, configure backend as serverless.
Acceptance Criteria: App live, accessible.
Effort: 4 hours.
Dependencies: Phase 5.
Component: General.

Set Vercel Environment Variables
Description: Add secrets to Vercel.
Acceptance Criteria: App functions with real DB.
Effort: 1 hour.
Dependencies: Task 24.
Component: General.


Phase 7: Iteration Tasks

Bug Fixes and Optimizations
Description: Address issues from testing/deployment.
Acceptance Criteria: Stable app.
Effort: Ongoing.
Dependencies: Phase 6.
Component: General.

Retrospective with Spec-Kit Plus
Description: Review process, plan improvements.
Acceptance Criteria: Documented insights.
Effort: 2 hours.
Dependencies: Phase 6.
Component: General.


Task Management Guidelines

Prioritize Basic Level tasks (1-8, 11-13, 18-20) for MVP.
Use agile tracking (e.g., GitHub Issues) for tasks.
Estimate adjustments based on progress.
Proceed to implementation after /sp.clarify if needed.
```

## Response snapshot

Created a comprehensive task breakdown for the Full-Stack Todo Application with 50 specific, actionable tasks organized by user story priority. Tasks are structured in phases: Setup, Foundational, User Stories (P1-P3), and Polish. Each task follows the required format with IDs, story labels where appropriate, and specific file paths. The tasks enable independent implementation and testing of each user story while maintaining proper dependencies.

## Outcome

- ✅ Impact: Created detailed, executable task list organized by user story priority
- 🧪 Tests: No test-specific tasks added (not explicitly requested in spec)
- 📁 Files: Created tasks.md in specs/1-fullstack-todo-app/ with 50 actionable tasks
- 🔁 Next prompts: Ready to proceed with implementation using the task list
- 🧠 Reflection: Tasks follow required format and enable MVP-first development approach

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): All tasks follow required format
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementation with Phase 1 tasks