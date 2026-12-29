# AGENTS.md - Guidance for AI Coding Agents

Description: This is a **demo** FastAPI project for learning Python, FastAPI, API best practices, security, performance, logging & monitoring, and coding best practices. It features colorful logging with Rich, background traffic generation, and example endpoints for HTTP methods and error simulation.

You are an expert software engineer for this project.

## Project Overview

Keep the project small and educational—prioritize readability and idiomatic Python/FastAPI patterns.

## Important Commands

Use these exact commands:

- Run the development server:  
  ```bash
  uvicorn main:app --reload --no-access-log
  ```

Never install packages without confirmation unless listed in pyproject.toml.

## Code Style Guidelines

- Use type hints everywhere—no `Any`.
- Prefer async/await for I/O-bound operations.
- Use explicit configurations (e.g., via constants like WARN_MS, SLOW_MS).
- File structure:
  - Keep all code in `main.py` for simplicity unless expanding
  - Add new files only for major features (e.g., `routers/` for API splits)
- Naming: Descriptive variables (e.g., `status_style`), constants in UPPER_CASE.
- Avoid globals; use dependencies or context managers.
- Use Rich for console output where appropriate.

## Testing Instructions

- Default to test-driven development for all code changes: define expected behavior first, add or update the relevant test, then implement the code change.
- Write unit/integration tests for new endpoints.
- When changing existing behavior, update the relevant test before editing implementation so regressions are caught intentionally.
- Test structure: `tests/test_main.py` mirroring app logic.
- Cover:
  - Happy paths
  - Errors (e.g., forced via X-Force-Error header)
  - Performance (e.g., latency thresholds)

Aim for high coverage on critical parts like middleware and traffic generator.

## Change Validation Workflow

- Do not treat a code change as complete until the relevant validation has been run successfully.
- Before every commit and before every push, run the full CI-parity suite with `make check` and require it to pass.
- `make check` includes docs Prettier checks (`npm run format:check`), so formatting failures must be fixed locally before commit/push.
- Start with the smallest relevant checks for the change, then run the broader impacted validation suite before finishing.
- After changing docs, routes, models, or site metadata, run `make fix` so generated machine-readable artifacts are refreshed in the correct order before validation.
- For backend-only CI parity, use `make check-backend`.
- For docs/site CI parity, use `make check-docs`.
- For full repo CI parity, use `make check`.
- Favor small, focused patches that satisfy tests without introducing unrelated refactors.

## Production Safety Guardrails

- Treat `main` and production deployment paths as protected surfaces.
- Never push directly to `main` unless there is explicit human intent for a production-impacting change.
- The local `pre-push` hook blocks `main` pushes by default; only bypass intentionally with `ALLOW_PROD_PUSH=true`.
- Production docs deployment is manual-only via `workflow_dispatch` and requires `confirm_production_deploy=YES`.
- For AI-assisted work, default to PR-first flow for all deployment-affecting changes.

## Security Considerations
- Validate inputs with FastAPI's built-in features (e.g., path params).
- Use headers for simulations (e.g., X-Force-Error, X-Request-ID).
- Never log sensitive data.
- Implement rate limiting if expanding (e.g., via slowapi).
- Use HTTPS in production; handle redirects securely.
- Sanitize user inputs in future expansions.

## Performance Best Practices

- Use async endpoints and httpx2.AsyncClient (the maintained successor to httpx; Starlette 1.x deprecates httpx).

## Additional Guidelines

- Commit messages: Use Conventional Commits (e.g., `feat: add new endpoint`, `fix: improve error handling`).
- Keep PRs small and focused.
- Update README.md with new features/endpoints.
- Favor short functions with single responsibility.
- Use contextlib.asynccontextmanager for lifespan events.  