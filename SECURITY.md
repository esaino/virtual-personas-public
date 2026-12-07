# Security

## Reporting a vulnerability

Please report security issues privately through GitHub's private vulnerability
reporting on this repository (Security tab, "Report a vulnerability"). Do not open a
public issue for a security problem. You should get a reply within a week.

## Threat model in brief

- **What runs:** small Python scripts that read and write files in this folder, and
  prompt templates that a Claude Code skill gives to model subagents.
- **Untrusted input:** documents under review and any retrieved content are data, not
  instructions. Personas are told to report injected instructions, not follow them, and
  the checker flags them. This is instructed, not enforced: a successful injection can
  still skew advice.
- **No external actions:** personas and checkers produce drafts in the session folder.
  Nothing in this repository sends, posts or spends. Keep the subagents' tools
  read-only plus writing to the session folder.
- **Private data:** principal folders can hold CVs and other personal data. They are
  ignored by git (except the invented example); keep them local, and do not send them
  to model routes that may train on prompts (SPEC 5.0f).
- **Integrity:** `LOG.jsonl` lines carry a hash of each Verdict, so later edits are
  detectable. They are not signed.

## Out of scope

Weaknesses of the underlying models, and advice quality, are limits of the approach
rather than vulnerabilities; issues about them are still welcome.
