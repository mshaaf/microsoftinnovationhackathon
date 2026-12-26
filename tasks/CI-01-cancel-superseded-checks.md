---
id: CI-01
title: "Cancel superseded mock CI runs"
phase: 3
lane: shared
status: review
owner: "mshaaf"
depends_on: []
research: []
branch: "task/CI-01-cancel-superseded-checks"
---

## Goal

Keep the full mock check for the current revision while releasing runners that are testing older revisions of the same PR or main. CI only checks the checkout. It has no deployment step.

## Files you may touch

- .github/workflows/ci.yml
- scripts/tests/test_ci.py
- scripts/dev.sh, frontend/playwright.config.ts and backend/tests/smoke_app.py (mock browser-test clock)
- backend/app/features/programs/test_programs.py (S07 test clock only)
- tasks/CI-01-cancel-superseded-checks.md

## Acceptance criteria

- [x] Independent PRs and main pushes cannot cancel one another.
- [x] The newest run still performs the complete mock check.
- [x] Regression test and local mock checks pass.

## Log

- Confirm the existing workflow triggers and check command.
- Test cancellation scope and retention of the full check.
- Group runs by workflow and ref, then run the local gate.
- The first full run exposed S07 reading the wall clock after the mock registration deadline. Use the same historical test date as the declarations tests so retries can verify the fixture.
- The unchanged S07 browser check reproduced the same date drift. Give only its mock smoke server a fixture clock, keeping the actual API route and existing assertions.
- Learned: The two S07 checks use a fixed declaration but had a moving reference date. The mock test clock keeps them deterministic without changing eligibility logic.
- Local verification passed with 188 Python tests, 44 frontend tests and 10 browser checks. Three live cases stayed disabled.

```text
  ✓   3 e2e/journey.spec.ts:18:1 › a survivor can walk through every placeholder stage (2.7s)
  ✓   4 e2e/journey.spec.ts:57:1 › S07 journey and chat work in Spanish (959ms)
  ✓   5 e2e/keyboard.spec.ts:49:1 › survivor can reach the next stages with keyboard only (4.9s)
  ✓   6 e2e/letter.spec.ts:8:1 › letter draft fields stay in the browser (1.1s)
  ✓   7 e2e/programs.spec.ts:3:1 › S07 sees five program cards in Spanish urgency order (925ms)
  ✓   8 e2e/stage1.spec.ts:3:1 › stage 1 happy path in mock mode (342ms)
  ✓   9 e2e/stage1.spec.ts:21:1 › multi-county ZIP asks the survivor to choose (419ms)
  ✓  10 e2e/stage1.spec.ts:33:1 › ZIP without an active declaration shows other help (340ms)

  10 passed (14.8s)
```

## How to verify

Run `make check` in mock mode with dependencies and Playwright Chromium installed. Expect the full suite to pass, including S07. Confirm that CI groups include both the workflow and ref. Pushing a second revision to a PR should cancel its older check without affecting other PRs or main.
