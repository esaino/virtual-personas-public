# Verification: 2026-12-07-locker-api-review

> Illustrative sample, written by hand to show the file formats. Not a model run.

Checker model: sonnet (no persona used it). Verification written before judging.

Counts: SUPPORTED_FACT 8, OPINION 1, CONTRADICTED 0, NOT_ENOUGH_EVIDENCE 1, MISLABELLED 0.

| Claim | Status | Evidence |
|---|---|---|
| SE-C5 | NOT_ENOUGH_EVIDENCE | Keypad guessing follows from SE-C3 and SE-C4. "Replaying the open call" does not: requests are signed, and the note does not say whether a signed request can be replayed |
| SE-C1 | SUPPORTED | "signed with a per-locker secret" |
| SE-C2 | SUPPORTED | Follows from SE-C1 |
| SE-C3 | SUPPORTED | "six digits" |
| SE-C4 | SUPPORTED | "no limit on wrong code attempts" |
| SE-C6 | SUPPORTED | "the locker address and the pickup code" |
| SE-C7 | SUPPORTED | Follows from SE-C6; the note gives no per-partner scoping |
| SE-C8 | SUPPORTED | "never expire" |
| SE-C9 | SUPPORTED | "full request body for 90 days" |
| SE-C10 | OPINION | Correctly labelled |

Untagged load-bearing statements: none. Decisive statements in an appendix: none.
Effect on the answer: the keypad finding stands on SE-C3 and SE-C4; the replay path is
treated as UNVERIFIED.
