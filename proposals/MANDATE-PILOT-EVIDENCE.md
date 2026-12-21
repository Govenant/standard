# Mandate pilot evidence proposal

## Proposal only: no normative change

This nonnormative checklist proposes an evidence packet for the mandate pilot in
[Govenant/standard#1](https://github.com/Govenant/standard/issues/1).
It changes no standard, grants no authority, and certifies no unaudited pilot.
Its usefulness assumes no production availability, customer, revenue, or success.
This is a partial delivery; parent completion and deployment each require their
own recorded evidence and authority.

Pinned sources at `53717fe07e2637d332ec9f7b1c5baf9e0268463f`:

- [standard/09-AUDIT-INSTRUMENT.md, §§9.1, 9.4–9.5](https://github.com/Govenant/standard/blob/53717fe07e2637d332ec9f7b1c5baf9e0268463f/standard/09-AUDIT-INSTRUMENT.md)
  supplies evidence, recency, independent refutation, and reporting rules.
- [standard/05-GOVERNED-ACTION.md, §§5.1–5.3](https://github.com/Govenant/standard/blob/53717fe07e2637d332ec9f7b1c5baf9e0268463f/standard/05-GOVERNED-ACTION.md)
  supplies the governed action sequence and trace by ID.

## Execution, verification, acceptance

- [ ] **Execution:** declare mandate scope, source clause and item IDs,
  charter-mapped adoption, accountable owner, granted authority, duty/run ID,
  validation result, terminal action, outcome predicate, prediction, and grading
  horizon. Link execution receipts to the deployed revision.
- [ ] **Verification:** an independent reader resolves source-of-truth outcome
  rows and traces clause → item → adoption → duty → action → decision → prediction
  → outcome. Paste query
  commands and results with code `file:line` citations. Runs, logs, and writer
  assertions alone cannot establish delivery. Record an independent refutation
  attempt for every proposed PASS.
- [ ] **Acceptance:** the authorized reviewer records a separate decision against
  the declared outcome predicate and evidence, including failed or blocked checks.
  Execution or successful local text checks cannot substitute for acceptance.

## Audited production findings required

- [ ] Compare declared versus actual people, model/tool use, elapsed time, cost,
  limits, and outcomes. Record units, measurement windows, variance, unavailable
  measurements, and missing declarations; never invent resource usage.
- [ ] Record source identity, revision, environment, observation/audit timestamps,
  newest relevant row timestamp and age, and the period each query covers.
- [ ] Include independently verified outcomes, receipt references, completed runs
  versus outcome rows, stuck/expired items, and coverage gaps with denominators.
  Account for every mandate item with evidenced status and named blockers.
- [ ] Preserve negative findings: empty tables, missing outcomes, silent misses,
  failed gates, contradictory evidence, and unsuccessful refutation attempts.
  Record method, result, severity, and next evidence needed.

## Missing live proof blocks codification

Production proof: **NOT RUN**; no independently read real-system receipt is
provided here. Keep a gap register naming each missing proof, responsible role,
next check, and acceptance it blocks. Missing, stale, or contradictory proof
blocks codifying or certifying this pilot.

Local checks establish document structure and bounds only. Any test examples
must use labeled synthetic constants, never claim live proof. Keep evidence,
fixtures, and scratch outside the checkout. Codification requires audited
production findings and a separately authorized normative proposal.
