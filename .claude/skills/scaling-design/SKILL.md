---
name: scaling-design
description: Checklist for designs that outgrow this in-memory demo, such as a database, cache, queue, background worker, or multiple processes.
---

Use this only when the task adds one of those pieces. First confirm the demo needs it, and ask
before adding a dependency.

1. **State**: `InMemoryBookStore` is per process and lost on restart. Multiple workers need shared storage first.
2. **Database**: async driver, explicit pool size, indexes on filter and sort columns, bounded queries.
3. **Cache**: a TTL on every entry, and a plan for invalidation and stampedes.
4. **External calls**: one `httpx2.AsyncClient` managed in `lifespan`, explicit timeouts, retries with backoff and jitter for idempotent calls only, a concurrency cap.
5. **Background jobs**: idempotent, retried a bounded number of times, with failures kept for inspection. In-process tasks must be cancelled in `lifespan`.
6. **Observability**: carry `X-Request-ID` through, and measure latency, error rate, and queue depth.
