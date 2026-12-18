# Proof-of-concept policy

Modified for security-audit. See [NOTICE](../NOTICE) for licensing and
upstream attribution.

The original stays read-only in all modes. Test execution is a separate
decision. In `static` mode never run or import target code, including
discovery, setup, build hooks and tests. Reviewing a supplied test log does
not count as running the test.

In `isolated` mode name the question, the smallest relevant existing check,
the expected distinguishing observation and the legitimate behavior that
must still work. Confirm the operator authorized this execution and cost.
Inspect startup, fixtures, subprocesses and cleanup first. A path supplied
by the repository is not permission to execute it. If existing evidence
already settles the question, don't rerun a suite for reassurance.

Apply **all** the controls below before any target execution, including
builds, imports, tests or instrumentation. The gate validates records; it
is not an executor or sandbox.

## Allowed

- Our own processes in a private scratch directory outside the target:
  `scratch=$(mktemp -d "${XDG_RUNTIME_DIR:-$HOME}/scan-XXXXXX")` (mode 0700).
  Not a fixed name under a shared `/tmp`: other users can read or pre-create
  it. Remove it afterwards.
- Execution only in a disposable copy of the target inside scratch, never in
  the target itself. The copy must not share writable hard links with the
  original. Python runs with `-B` (or `PYTHONDONTWRITEBYTECODE=1`) even in the
  copy; imports otherwise write `__pycache__`.
- Target execution requires an independently configured, verified sandbox:
  - A filesystem/mount allowlist exposes only the disposable copy and approved
    runtime/dependency paths. Runtime mounts are read-only; writable storage
    is limited to private disposable workspace. Do not expose the original
    checkout, host home, agent configuration, credential files or host sockets.
    Never bind an entire home directory just to make an interpreter work.
  - Network access is denied. Environment and inherited descriptors do not
    expose credentials, agents, or connected service sockets.
  - The whole process tree is bounded: a wall-clock limit with forced-kill
    escalation and descendant cleanup, plus total memory and process limits
    sized to what the host can spare. A per-process address-space cap alone
    does not bound a forking workload's total memory.
- Before target execution, verify the actual sandbox configuration with a
  harmless host-side canary outside its allowlist (never create it in the
  target): the sandbox cannot read or overwrite it, but can write an internal
  disposable canary. Verify network denial and the process-tree limits too.
  Preserve the configuration and preflight results as evidence. Recheck after
  any change to mounts, runtime, credentials, networking, or resource policy.
- `env -i`, changing `HOME`, a scratch copy, `python -B`, or `unshare -rn`
  alone is **not** filesystem isolation. A sandbox tool's presence is not
  proof of safe configuration. This skill does not provision a sandbox or
  grant permission to loosen one. If any required control cannot be verified,
  do not execute target code: use static trace and record the exact limitation.
- Use small inputs first and only approved dependencies available in that
  sandbox. Never modify the target or weaken isolation to make a PoC work.

## Forbidden

- Shared infrastructure and other owners' hosts, processes, and files.
  No PoCs against the team server, no stored payloads teammates would execute,
  no probing of neighboring services.
- Using discovered credentials, contacting services to "validate" them, or
  transmitting target code through external tools/services. OSV queries send
  package names and versions only, never source or credentials. The agent's
  model-provider boundary is addressed separately in `SKILL.md`.
- Persistent effects: no new accounts, keys, files outside scratch, or
  configuration changes as a side effect. Clean up and verify.

## Execution receipts

Record each planned check's disposition in `scan-state.json` → `checks`.
Use a unique ID, matching the planned ID for a required check. If an
authorized retry is needed, retain the prior receipt, give the retry a new
ID, and record the substitution and reason in the pass note. Update the
corresponding `required_checks` entry, never just drop it.

For a check that never started:

```json
{"id":"round-trip","test":"Existing export/import round-trip test",
 "outcome":"blocked","observation":"Network isolation could not be verified; not run."}
```

If target code ran, include these additional fields:

- `approval`: scope and provenance of authorization, without private identifiers.
- `snapshot_digest`: reviewed source identity verified against the copy before
  execution. Verify dependencies, runtime, configuration and any supporting
  files separately. Keep private preflight evidence outside the sandbox.
- `preflight`: evidence for each required control above, including the actual
  resource limits, canaries and the verified configuration.
- `cleanup`: what was discarded and how cleanup was confirmed. If uncertain,
  stop, disclose remaining effects and resolve before claiming completion.

`test` identifies the check and environment. Record the expected and actual
observation and its limits. Use `passed` or `failed` only for a reached,
inspected assertion. An assertion failure can be useful evidence; the
exit code alone does not decide a finding. Use `inconclusive` for setup
failure, timeout, empty selection or an ambiguous observation after launch.
Neither `blocked` nor `inconclusive` is proof for or against a candidate.
Preserve the missing check as a gap if material. Keep credentials, raw
payloads, private paths and unsanitized logs out of all artifacts.

For standalone triage or fix verification report the same facts alongside
the relevant result; no full scan directory is required.
