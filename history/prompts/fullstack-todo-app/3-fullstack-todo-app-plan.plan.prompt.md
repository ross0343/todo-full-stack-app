---
id: 3
title: Fullstack Todo App Plan
stage: plan
date: 2026-01-01
surface: agent
model: claude-sonnet-4-5-20250929
feature: fullstack-todo-app
branch: 1-fullstack-todo-app
user: USER
command: sp.plan
labels: [planning,todo-app,architecture,fullstack]
links:
  spec: specs/1-fullstack-todo-app/spec.md
  plan: specs/1-fullstack-todo-app/plan.md
  research: specs/1-fullstack-todo-app/research.md
  data-model: specs/1-fullstack-todo-app/data-model.md
  adr: null
  pr: null
files:
 - specs/1-fullstack-todo-app/plan.md
 - specs/1-fullstack-todo-app/research.md
 - specs/1-fullstack-todo-app/data-model.md
 - specs/1-fullstack-todo-app/quickstart.md
 - specs/1-fullstack-todo-app/contracts/api-contract.md
tests:
 - none
---

## Prompt

```text
Full-Stack Todo Application
Planning Overview
This plan outlines the step-by-step development process for the full-stack Todo application, adhering to the specifications in /sp.specify and the constitution in /sp.constitution. The plan is structured into phases using Claude Code + Spec-Kit Plus for global application: preparation, backend development, frontend development, integration, testing, deployment, and iteration. Each phase includes tasks, dependencies, timelines (estimated in sprints assuming 2-week sprints), responsible components, and potential risks/mitigations. Use TypeScript for frontend, Python for backend, with a monorepo structure.
Project Architecture

Overall Structure: Monorepo with folders: /frontend (Next.js), /backend (FastAPI), /shared (types/models if needed), /docs.
Data Flow: User authenticates via Better Auth (JWT issued), frontend sends API requests with JWT, backend verifies and processes via SQLModel to Neon DB.
Scalability Considerations: Neon Serverless for DB auto-scaling; Vercel for hosting with serverless functions.
Security: JWT verification middleware, input validation, HTTPS enforcement on Vercel.
Performance Goals: <1.5s FCP via SSR in Next.js, optimized queries, caching where possible.
Tools Integration: Claude Code for code gen, Spec-Kit Plus for phase management and reviews.

Phase 1: Preparation (Sprint 1)

Tasks:
Set up monorepo with Git, initialize frontend (npx create-next-app@latest --ts) and backend (poetry new backend, add FastAPI, SQLModel).
Configure environment variables: BETTER_AUTH_SECRET, DATABASE_URL.
Install dependencies: Frontend - shadcn/ui (npx shadcn-ui@latest init), Tailwind CSS; Backend - FastAPI, SQLModel, pydantic, jwt libs.
Define shared types: Task model in TypeScript and Python (use pydantic for backend models).
Set up Neon DB: Create project, get connection string, initialize schema with SQLModel.

Dependencies: None.
Timeline: Days 1-3.
Risks/Mitigations: Dependency conflicts – Use virtual envs/poetry for backend, yarn/pnpm for frontend.
Milestone: Working repo with basic setup, DB connected.

Phase 2: Backend Development (Sprint 1-2)

Tasks:
Implement database models with SQLModel: Users, Tasks as specified.
Set up FastAPI app: Routers for auth (integrate Better Auth if backend-needed, else handle JWT verify).
Add JWT middleware: Dependency to extract/verify token, inject user_id.
Implement API endpoints:
GET /api/{user_id}/tasks: With query params for filter/search/sort.
POST /api/{user_id}/tasks: Create with user_id from token.
GET/PUT/DELETE /api/{user_id}/tasks/{id}: Ownership check.
PATCH /api/{user_id}/tasks/{id}/complete: Toggle, recurring logic (if recurring, create new task on complete).

Handle errors: Custom exceptions, status codes.
Basic auth endpoints if not fully handled by Better Auth.

Dependencies: Phase 1.
Timeline: Days 4-10.
Risks/Mitigations: JWT config mismatch – Test with shared secret early.
Milestone: Local backend running, testable with Postman (endpoints return data, auth enforced).

Phase 3: Frontend Development (Sprint 2-3)

Tasks:
Set up Next.js App Router: Pages for auth (signup/signin), dashboard (task list).
Integrate Better Auth: Configure JWT plugin, handle login/signup, store token.
API Client: Use fetch or axios with interceptors to attach JWT.
Implement Basic Features: Task list (use shadcn/ui Table or Card), add/edit modal (Form), delete button, complete toggle.
Intermediate Features: Priority/tags in form (Select/MultiSelect), search input, filter/sort dropdowns (update query params).
Advanced Features: Date picker (shadcn/ui), recurring select, browser notifications (use Web Notifications API).
Design: Tailwind classes for glassmorphism (backdrop-blur-md bg-white/30), gradients (bg-gradient-to-br from-blue-500 to-purple-600), responsive (grid-cols-1 md:grid-cols-2).
Theme Toggle: Use next-themes or custom, with dark: classes.
Accessibility: Add ARIA to components, keyboard handlers.
Performance: Use Suspense for loading, optimize images if any.

Dependencies: Phase 2 (for API integration).
Timeline: Days 11-20.
Risks/Mitigations: UI inconsistencies – Rely on shadcn/ui for base, customize minimally.
Milestone: Local frontend running, features interactive with mock data first, then real API.

Phase 4: Integration and Authentication (Sprint 3)

Tasks:
Connect frontend to backend: Test API calls with auth.
Ensure user isolation: Verify only own tasks shown.
Handle token expiry: Refresh or redirect to login.
Implement recurring logic: Backend triggers new task creation.
Notifications: Request permission, schedule on due dates (use setTimeout or service workers).

Dependencies: Phases 2-3.
Timeline: Days 21-24.
Risks/Mitigations: Auth mismatches – Unit test JWT flow end-to-end.
Milestone: Full app flow: Signup, add task, view, etc., with auth.

Phase 5: Testing (Sprint 4)

Tasks:
Backend: Pytest for endpoints, auth, edge cases (invalid token, non-owned task).
Frontend: React Testing Library for components, user flows.
E2E: Use Cypress or Playwright for full flows.
Accessibility: Lighthouse audits, manual keyboard testing.
Performance: Measure FCP with web vitals.

Dependencies: Phase 4.
Timeline: Days 25-28.
Risks/Mitigations: Flaky tests – Mock APIs/DB for consistency.
Milestone: 90%+ coverage, all features passing.

Phase 6: Deployment (Sprint 4)

Tasks:
Configure Vercel: Deploy frontend, backend as serverless (use vercel.json for API routes).
Set env vars on Vercel.
Domain setup if needed.
Monitor: Vercel analytics for performance.

Dependencies: Phase 5.
Timeline: Days 29-30.
Risks/Mitigations: Deployment failures – Test locally with vercel cli.
Milestone: Live app on Vercel.

Phase 7: Iteration and Review (Post-Deployment)

Tasks:
Gather feedback, fix bugs.
Optimize based on real usage (e.g., query indexing in DB).
Use Spec-Kit Plus for retrospective.

Timeline: Ongoing.
Risks/Mitigations: Scalability issues – Monitor Neon/Vercel metrics.

Resource Allocation

Team: Assume solo dev or small team; use Claude Code for boilerplate.
Budget: Free tiers for Neon/Vercel.
Tools: VSCode, GitHub for repo.

Proceed to /sp.clarify for any ambiguities, then implementation.
```

## Response snapshot

Created a comprehensive implementation plan for the Full-Stack Todo Application including technical context, constitution compliance check, project structure, research findings, data models, API contracts, and quickstart guide. All constitution principles have been verified and incorporated into the design with successful completion of Phase 0 research and Phase 1 design.

## Outcome

- ✅ Impact: Created complete implementation plan with all required artifacts for development
- 🧪 Tests: No tests needed for planning phase
- 📁 Files: Created plan.md, research.md, data-model.md, quickstart.md, and api-contract.md in specs/1-fullstack-todo-app/
- 🔁 Next prompts: Ready to proceed with task generation using /sp.tasks
- 🧠 Reflection: Plan aligns with constitution principles and feature specifications

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): All constitution checks passed
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Generate tasks using /sp.tasks