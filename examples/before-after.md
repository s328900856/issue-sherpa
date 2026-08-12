# Before / After triage example

This is a synthetic example for documentation. It is not a report from a real user and does not represent adoption metrics.

## Before: the issue as received

> After upgrading, sync stopped. Please fix ASAP.

## After: an actionable maintainer brief

- **Type:** Bug
- **Priority:** P2 (important, but no confirmed data loss or outage)
- **Known:** Sync changed after an upgrade.
- **Missing:** version, operating system, reproduction steps, expected result, error text/logs.
- **Next action:** Ask for the missing fields and a redacted sync error, then reproduce on the reported version.
- **Reply draft:** “Thanks for the report. Could you share the version, OS, exact steps, expected result, and the full error text with secrets removed? That will let us reproduce the regression safely.”

Run the local scorer against the included issue fixtures to reproduce the workflow.
