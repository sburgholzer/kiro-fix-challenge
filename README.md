# Kiro Fix Challenge

Kiro Day 3 Challenge submission: Fix buggy backend code using Kiro's Autopilot to investigate and repair real bugs — going from red tests to green.

## About

This repo contains 11 backend challenge cases — each with intentionally buggy code and tests that verify correct behavior. For this submission, Kiro was pointed at 4 cases spanning different bug categories (API architecture, observability, transaction ordering, and idempotency), investigated each root cause, and fixed the code so the tests pass.

These cases were chosen because they require meaningful investigation across multiple files and non-trivial fixes — not one-line typo corrections.

## Demo

[![Watch the demo](https://img.youtube.com/vi/GiLDW1cpBFU/maxresdefault.jpg)](https://youtu.be/GiLDW1cpBFU)

## What Kiro Did

This repository contains four backend bugs that represent common production pitfalls. Kiro diagnosed each by running the failing test suites, reading the source, and applying targeted fixes.

**Duplicate orders on retry (BFL-0003):** The `/orders` endpoint accepted an `Idempotency-Key` header but never checked if an order with that key already existed. Every retry created a new row. Kiro added a lookup-before-insert query to short-circuit on duplicates — the standard idempotency pattern.

**Untrackable logs (BFL-0005):** Error logs were plain strings with no request correlation. Kiro added middleware to propagate (or generate) an `X-Request-ID` header and switched to structured JSON logging with `request_id`, `event`, `user_id`, and `order_id` fields in every log record.

**Pagination drift (BFL-0008):** Offset-based pagination broke when new rows were inserted between page requests, causing duplicates. Kiro replaced the offset approach with cursor-based pagination using `WHERE id < cursor`, making page boundaries immune to concurrent inserts.

**Premature commit (BFL-0009):** A background job committed "confirmed" status to the database before calling an external notification service. If the notification failed, the order was stuck in a ghost state. Kiro reordered operations so the external call happens first — only committing on success.

In each case, Kiro's workflow was the same: run tests to surface the symptom, trace the code path to the root cause, apply the minimal correct fix, and verify all tests pass.

## Submission Cases (Fixed by Kiro)

| Case | Bug | Category | Complexity |
|------|-----|----------|------------|
| **BFL-0003** | Retry Without Idempotency Creates Duplicate Orders | Idempotency / Consistency | Lookup-or-create with unique constraint enforcement |
| **BFL-0005** | Missing Request ID Makes Debugging Impossible | Observability / Middleware | New middleware + structured JSON logging |
| **BFL-0008** | Offset Pagination Skips or Duplicates Items | API Architecture | Multi-file redesign: offset → cursor pagination |
| **BFL-0009** | Background Job Commits Too Early Before External Call | Transaction Ordering | Rethink commit boundaries around external calls |

## All Cases in Repo

The remaining cases are intentionally left unfixed as additional exercises.

| Case | Bug | Category |
|------|-----|----------|
| BFL-0001 | User Can Read Another User's Order | Security / Auth |
| BFL-0002 | N+1 Queries Hidden Behind a Simple Endpoint | Database Performance |
| BFL-0004 | Lost Update When Two Requests Change Balance | Concurrency / Database Locking |
| BFL-0006 | Cache Returns Stale User Profile After Update | Caching / Redis |
| BFL-0007 | Blocking Code Inside Async Endpoint | Performance / Async |
| BFL-0010 | Missing Database Constraint Allows Duplicate Emails | Database Integrity |
| BFL-0011 | Timeout Without Cancellation Leaves Work Running | API / Cancellation |

## How to Run

```bash
# Run a single case
make test CASE=BFL-0003

# Run all four submission cases
make test CASE=BFL-0003 && make test CASE=BFL-0005 && make test CASE=BFL-0008 && make test CASE=BFL-0009
```

Requires Docker Desktop.

### BFL-0003 — Idempotency Key Ignored on Order Creation

The endpoint required an `Idempotency-Key` header and the model stored it, but the repository never checked for an existing order with the same key — creating duplicates on retry. Kiro added a lookup-before-create pattern with a unique database constraint on the idempotency key column, so retried requests return the original order instead of creating a new one.

### BFL-0005 — Request ID Middleware + Structured Logging

The app logged unstructured error messages with no way to correlate logs to specific requests. Kiro built a middleware that extracts `X-Request-ID` from incoming headers (or generates a UUID), attaches it to the response, and injects request context into structured JSON log records. The endpoint's logging was rewritten to emit machine-readable events with `request_id`, `user_id`, and `order_id` fields.

### BFL-0008 — Offset Pagination → Cursor Pagination

The endpoint used `OFFSET`-based pagination, which skips or duplicates items when new records are inserted between page requests. Kiro redesigned the pagination to use cursor-based navigation: the response includes a `next_cursor` field, and subsequent requests pass that cursor to fetch the next page using a `WHERE id < cursor` clause. This required changes across the schema (new response model), repository (new query logic), and app layer (new query parameters).

### BFL-0009 — Premature Commit in Background Job

The `confirm_order` function committed the order status to "confirmed" before calling the notification service. If the notification failed, the order was permanently stuck as "confirmed" without actually being confirmed end-to-end. Kiro restructured the transaction so the status change only commits after the external call succeeds, and rolls back if it fails.

## Attribution

Case designs and tests are from [Backend Failure Lab](https://github.com/mxm-mrz/backend_failure_lab) by [@mxm-mrz](https://github.com/mxm-mrz) (MIT License). This repo extracts those cases as a standalone project for the Kiro Day 3 challenge.

## License

MIT — see [LICENSE](LICENSE)
