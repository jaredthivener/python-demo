# Pinned digests never receive patches. To refresh one, copy the digest printed by:
#   docker buildx imagetools inspect cgr.dev/chainguard/python:latest
FROM cgr.dev/chainguard/python:latest-dev@sha256:70f24621cb7ba9e617eef004b9e195978024dcb0f2cfa0ef9f8f73928bc5e808 AS build
USER root
ENV UV_PYTHON_DOWNLOADS=never
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev

FROM cgr.dev/chainguard/python:latest@sha256:d490e5ff929cbdd22e93dc99c11eb67d568360d054e8675f2f3f6dc643341bc9
ENV PATH="/app/.venv/bin:$PATH"
WORKDIR /app
COPY --from=build /app/.venv ./.venv
COPY main.py ./
USER 65532
ENTRYPOINT ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
