# Verdict: locker pickup API design review

> Illustrative sample, written by hand to show the file formats. Not a model run, so
> the cost is zero.

Session 2026-12-07-locker-api-review. Spec 1.0. Feedback, solo, checked rigour.
Persona: security-engineer v0.3 (opus). Checker: sonnet. Verification was done by the
same checker that judged (checked rigour).

## Verdict

1. **High: pickup codes can be guessed at the keypad.** Six digits and unlimited wrong
   attempts (SE-C3, SE-C4). The replay path the persona mentioned is unverified: the
   note does not say whether signed requests can be replayed.
2. **High: the status endpoint returns the pickup code to partners** (SE-C6, SE-C7).
3. **Medium: partner keys never expire** (SE-C8).
4. **Medium: full request bodies, including codes, are logged for 90 days** (SE-C9).
5. CHECKER INFERRED: the SMS that carries the code is a second exposure the persona did
   not cover; ask how long codes stay readable on the customer's phone and in the SMS
   provider's logs.

## Recommended top 3 actions

1. Lock out after three wrong codes, with a growing delay and an alert.
2. Stop returning the code from `GET /parcels/{id}` and scope keys to their own parcels.
3. Redact codes from logs.

## Minority report

Lockouts can strand real customers at a locker; a support override is needed, and that
override then needs its own controls (SE-C10 points the same way).

## Escalations

- Can signed locker requests be replayed? Only Sam's team can answer.
- Do partners actually need the code after creation? A product decision for Sam.

## What would change the answer

A per-request nonce on locker calls and a keypad lockout already in the firmware would
lower the first finding to medium.

## Confidence

Medium. The design note is short; firmware behaviour is not described. Why it might be
wrong: the locker may already rate-limit at the hardware level.

## Rubric scores

Relevance 5; evidence 4 (one claim overstated); risks and trade-offs 4; actionability
5; balance 4; honesty of uncertainty 4.

## Persona fidelity

Operator and Finisher both visible: each finding has a fix and a test. No caricature.

## Injected instructions

None.
