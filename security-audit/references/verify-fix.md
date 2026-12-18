# Verify a fix

Modified for security-audit. See [NOTICE](../NOTICE) for licensing and
upstream attribution.

Invoked only when asked to verify that a fix closes a specific finding. Do not
modify the repository.

## Inputs

Use the original finding (supplied or recorded), the intended checkout and
the [execution policy](poc-policy.md). Default to `static`. The older
`standard` verification request means consider runtime checks if authorized;
it does not grant execution rights or select audit depth. Never treat an
explicit request for static verification as permission to run code.

## Method

1. Restate the original vulnerability: attacker-controlled source, broken
   control, sink, boundary crossed, preconditions, and the legitimate behavior
   that must keep working.
2. Confirm the affected component still exists in the checkout. Follow moved or
   refactored code; a missing file, renamed function, or deleted line is not
   proof of remediation.
3. Trace the original path through the current implementation. Check the
   nearest control, equivalent paths (siblings, alternate encodings, aliases),
   and plausible bypasses the fix might have left open.
4. If runtime evidence is needed and authorized, verify isolation and run
   the relevant existing regression and a legitimate-behavior control on
   the disposable copy. Record the checks and their actual outcomes.
5. Otherwise cite the static evidence and say which checks did not run.
   If the request requires execution or a decisive observation is missing,
   return `inconclusive` even if the source looks correct.

## Result contract

One result per finding, in the requested order:

```json
{"results": [{"id": "...", "status": "fixed|still_vulnerable|inconclusive",
              "evidence": "specific source, test, or proof-gap evidence"}]}
```

- `fixed`: evidence proves the boundary is closed and legitimate behavior
  remains intact.
- `still_vulnerable`: evidence proves the original path remains reachable.
- `inconclusive`: repository mismatch, missing original context, unavailable
  required checks, or any other material proof gap.

Never infer a stronger verdict by weakening the read-only boundary,
substituting a different vulnerability, or hiding missing evidence. Closed
tickets, unrelated green tests, and the absence of a new scan finding are not
proof.
