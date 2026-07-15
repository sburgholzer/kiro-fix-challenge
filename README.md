# Kiro Fix Challenge

Kiro Day 3 Challenge submission: Fix buggy backend code using Kiro's Autopilot to investigate and repair real bugs — going from red tests to green.

## About

This repo contains 11 backend challenge cases — each with intentionally buggy code and tests that verify correct behavior. For this submission, Kiro was pointed at 3 cases spanning different bug categories (concurrency, pagination architecture, and transaction ordering), investigated each root cause, and fixed the code so the tests pass.

## Submission Cases (Fixed by Kiro)

| Case | Bug | Category |
|------|-----|----------|
| **BFL-0004** | Lost Update When Two Requests Change Balance | Concurrency / Database Locking |
| **BFL-0008** | Offset Pagination Skips or Duplicates Items | API Architecture / Cursor Pagination |
| **BFL-0009** | Background Job Commits Too Early Before External Call | Transaction Ordering |

## All Cases in Repo

The remaining cases are intentionally left unfixed as additional exercises.

| Case | Bug | Level |
|------|-----|-------|
| BFL-0001 | User Can Read Another User's Order | Beginner |
| BFL-0002 | N+1 Queries Hidden Behind a Simple Endpoint | Junior |
| BFL-0003 | Retry Without Idempotency Creates Duplicate Orders | Junior-Middle |
| BFL-0005 | Missing Request ID Makes Debugging Impossible | Beginner |
| BFL-0006 | Cache Returns Stale User Profile After Update | Junior |
| BFL-0007 | Blocking Code Inside Async Endpoint | Junior |
| BFL-0010 | Missing Database Constraint Allows Duplicate Emails | Junior |
| BFL-0011 | Timeout Without Cancellation Leaves Work Running | Middle-Advanced |

## How to Run

```bash
# Run a single case
make test CASE=BFL-0004

# Run all three submission cases
make test CASE=BFL-0004 && make test CASE=BFL-0008 && make test CASE=BFL-0009
```

Requires Docker Desktop.

## What Was Fixed and How Kiro Did It

<!-- TODO: Fill in 150-300 word explanation after fixes are complete -->

## Attribution

Case designs and tests are from [Backend Failure Lab](https://github.com/mxm-mrz/backend_failure_lab) by [@mxm-mrz](https://github.com/mxm-mrz) (MIT License). This repo extracts those cases as a standalone project for the Kiro Day 3 challenge.

## License

MIT — see [LICENSE](LICENSE)
