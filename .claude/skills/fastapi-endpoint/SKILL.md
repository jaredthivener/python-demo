---
name: fastapi-endpoint
description: Standards for creating or modifying FastAPI endpoints, Pydantic models, and endpoint tests in this repo.
---

Follow the contract the Books API in `main.py` already uses:

1. **Test first**: add or update the test in `tests/test_main.py`, using the `client` fixture, before changing `main.py`.
2. **Models**: request bodies set `ConfigDict(extra="forbid")` and bound every field. Every JSON endpoint declares `response_model` and a matching return type.
3. **Dependencies**: use the `Annotated` aliases (`BookStoreDep`, `Pagination`, `Search`, `ExistingBook`); do not reach into `app.state` from a route.
4. **Status codes**: POST creates return `201`. DELETE returns `200` with `DeleteResponse`. Missing resources return `404`, invalid input `422`.
5. **Pagination**: lists take `skip` and `limit` (default 20, max 100) and return `items`, `total`, `skip`, `limit`.
6. **Books routes** go on `books_router`, so `X-Force-Error` keeps working on all of them. Declare fixed paths such as `/search` before `/{book_id}`.
7. **Cover** the happy path, `422`, and `404` where a resource ID is involved.
8. **Finish**: update the API surface in `README.md`, then run `make fix` to refresh the generated OpenAPI artifacts.
