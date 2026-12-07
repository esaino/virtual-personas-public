# Principal: Sam Example

Type: person. Owner: Sam Example. Status: v1.0. **Invented example principal**: the
person, company and documents are fictional and exist only to show the file formats.

## Domain context

Domain expert: security-engineer

- Sam is the engineering lead at Example Lockers Ltd, a fictional company that runs
  parcel lockers in shopping centres.
- Typical questions: design reviews of small services, risk ratings for changes,
  whether a message to the team is ready to send.

## Approved sources

| Source | Status | Notes |
|---|---|---|
| `principals/example/profile.md` | **Approved** | Written by the (fictional) principal |

## Known errata

None.

## Isolation

A session for this principal reads only this folder and the shared `grounding/`
files its personas approve (SPEC 4.9).

## Panels

| Id | Name | Personas | Use |
|---|---|---|---|
| security-design-review | Security design review | security-architect, security-engineer, software-engineer, virtual-ciso | Reviewing a design before building |
| ai-build-review | AI build review | ai-specialist, ai-security-specialist, software-engineer | Deciding whether and how to build an AI feature |

## Input packs

| Persona | Rigour | Sources |
|---|---|---|
| editor | all | `principals/example/profile.md` |
