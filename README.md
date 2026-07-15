# Kiro Fix Challenge

Kiro Day 3 Challenge submission: Fix broken code using Kiro's investigation and repair capabilities.

## About

This repo contains multiple backend failure cases — each with intentionally broken code and failing tests. The challenge is to point Kiro at a broken case, let it investigate the root cause, and fix it without breaking anything else.

## Cases

| Case | Bug | Level |
|------|-----|-------|
| BFL-0001 | User Can Read Another User's Order | Beginner |
| BFL-0002 | N+1 Queries Hidden Behind a Simple Endpoint | Junior |
| BFL-0003 | Retry Without Idempotency Creates Duplicate Orders | Junior-Middle |
| BFL-0004 | Lost Update When Two Requests Change Balance | Middle |
| BFL-0005 | Missing Request ID Makes Debugging Impossible | Beginner |
| BFL-0006 | Cache Returns Stale User Profile After Update | Junior |
| BFL-0007 | Blocking Code Inside Async Endpoint | Junior |
| BFL-0008 | Offset Pagination Skips or Duplicates Items | Junior |
| BFL-0009 | Background Job Commits Too Early Before External Call | Middle |
| BFL-0010 | Missing Database Constraint Allows Duplicate Emails | Junior |
| BFL-0011 | Timeout Without Cancellation Leaves Work Running | Middle-Advanced |

## How to Run

```bash
# Run the broken version of a case (expect failure)
make broken CASE=BFL-0004
```

Requires Docker Desktop.

## What Was Broken and How Kiro Fixed It

<!-- TODO: Fill in 150-300 word explanation after Kiro fixes it -->

## Attribution

The broken code, tests, and case designs are from [Backend Failure Lab](https://github.com/mxm-mrz/backend_failure_lab) by [@mxm-mrz](https://github.com/mxm-mrz) (MIT License). This repo extracts those cases as a standalone project for the Kiro Day 3 challenge.

## License

MIT — see [LICENSE](LICENSE)
