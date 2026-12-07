Position: HIGH | Confidence: medium

Persona: security-engineer v0.3 (operator, finisher). Date: 2026-12-07.
Files read: personas/security-engineer.md, archetypes/operator.md, archetypes/finisher.md,
principals/example/panels.md, input.md.

> Illustrative sample, written by hand to show the file formats. Not a model run.

## What the material is for

A design note for a parcel locker API: partners create parcels, customers open a locker
with a six-digit code.

## What works as built

Locker requests are signed per locker [SE-C1, SOURCED], so a stolen secret affects one
locker, not the fleet [SE-C2, INFERRED].

## Findings by severity

**High: the pickup code can be guessed.** Codes are six digits [SE-C3, SOURCED] and
wrong attempts are unlimited [SE-C4, SOURCED]. A million combinations with no lockout
can be worked through at a keypad or by replaying the open call [SE-C5, INFERRED].
Fix: lock the door for a growing delay after three wrong codes and alert support.
Verify: a test that sends 20 wrong codes and expects the lockout.

**High: the status endpoint returns the pickup code.** `GET /parcels/{id}` returns the
code to partners [SE-C6, SOURCED]. Any partner key, or a bug in a partner app, then
exposes codes for parcels it should not see [SE-C7, INFERRED]. Fix: never return the
code after creation; scope each key to its own parcels. Verify: a test with partner A's
key on partner B's parcel expects 404.

**Medium: partner keys never expire** [SE-C8, SOURCED]. Fix: expiry and self-service
rotation. Verify: an expired key is refused.

**Medium: logs keep full request bodies for 90 days** [SE-C9, SOURCED], which includes
pickup codes. Fix: redact codes in logs. Verify: search the logs for a test code.

## What you might not be seeing

Customer support becomes the easiest way in if it can read codes or rotate keys on
request [SE-C10, OPINION].
