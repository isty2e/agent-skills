---
name: kata-task-management
description: >-
  Use for requests tied to tracked work (including task boundary reassessment on resumption or scope growth), work
  needing resumption, coordination, dependency management or follow-up, concrete out-of-scope or pre-existing
  problems warranting follow-up, and Kata operations including setup, epic and task management, closure, reopening
  and failed-mutation recovery.
license: MIT
---

# Kata Task Management

Use [Kata](https://www.katatracker.com/) as the shared task ledger for tracked work, without competing persistent TODOs
or status plans. Honor repository policy and approval boundaries; this skill grants no permission to replace mandated
trackers, install software/hooks, change bindings, or publish.

## When To Track

- If the request or current context provides concrete signs of an existing Kata owner (an issue reference, a known
  continuation, or a link from the relevant branch/PR), reuse that owner or make a scoped lookup before treating the
  work as untracked. A project binding alone does not require this search.
- Without an identified owner, decide whether work needs resumption, coordination, dependency management, or follow-up
  before further issue search or setup. Bounded, self-contained work needs no new issue. Size, step count, and duration
  alone do not decide this; expected resumption or handoff does.
- Register a tracking need when it emerges. Discarded possibilities and unaccepted suggestions are not commitments.
  Keep tracked work current, even on small requests. A closed issue can receive a useful comment without reopening.
- **Skip routine bookkeeping.** A check needs no new query if current evidence settles it, including ownership and
  dependencies. Leave adequate records unchanged. No per-turn reports just to demonstrate compliance.

## Incidental Findings

Assess concrete out-of-scope or pre-existing problems from available evidence before issue lookup. Skip speculation,
optional ideas and problems needing no follow-up.

Later investigation, decision, monitoring or action warranted? Track separately in Kata for triage even if the
request needs no issue. Uncertain impact can warrant investigation.

- Reuse the issue for the problem, adding only new evidence, or create one if none fits. Briefly record the
  trigger, impact, and where to find the evidence. Flag uncertainty without detouring into a full diagnosis.
- Continue the requested work. Filing doesn't commit anyone to a fix or make the issue a child or blocker.
  If the problem affects a required result, report that impact against the original completion conditions.
- Delegated reviewers return findings to the coordinator, who consolidates duplicates and files them once.
  If tracking is prohibited or unconfirmed, report what's pending and why at handoff or in the final response.

## Own And Organize Work

Kata owns tracked results, delivery conditions, assignments, priorities, schedules, dependencies, and remaining
commitments. Don't look for or create a separate plan just to use Kata.

- Keep work in its owning project, even across repositories. When an issue is needed, reuse the known owner or
  search open and closed issues for the same objective. Create only if none fits; use an idempotency key.
  No practice, tutorial, or scratch issues unless requested. Check and claim shared-queue ownership before
  execution. Claims don't expand scope.
- A **task** owns a bounded result and its completion conditions. An **epic** is the parent issue for tasks
  sharing an objective. Splitting changes neither the authorized scope nor what counts as delivered.
- Assess task boundaries at planning, on resumption, when scope grows, before moving to the next result, or when
  the next action is buried in history. **If the accepted scope had arrived all at once, which results would I
  manage separately?**
- Mark design-only scope in the proposal, design, or another accessible record. Track any separate promise to
  implement later as deferred work. Defer dated work with a future schedule, not just a deadline. For undated
  deferrals, set metadata `someday=true` and unset it to resume.

## Split Growing Work

When one tracked objective has multiple remaining results you can verify and resume separately, **create or reuse
a task for each under one epic before continuing**, even for one engineer, branch, PR, or release.

- Suppose A is done and B is not. What can now start? What could you defer, reassign, reprioritize, schedule,
  close, or reopen separately? Try the reverse where possible. Give work needing any such independent action its
  own issue; a checklist item can't be a dependency target. An internal prerequisite may need its own task.
- Count results, not routine steps, checks (even shared checks), or repairs of the same failure. Time, size, files,
  phases, PRs, and review rounds alone don't justify splitting. If one result remains, keep its issue. Don't create
  tasks for completed work or reorganize just because work resumed.
- If an open issue owns the whole objective, use it as the epic. If it owns just one result, keep its ID, scope,
  progress, and checks on that task. Reuse a fitting open epic or create one and link tasks with `parent`.
- Keep shared constraints, child links, integration checks, and delivery conditions on the epic. Link to results
  rather than copying them. Give each task its scope, completion checks, and next action.

## Preserve Dependencies

Before changing links or splitting, moving, replacing, closing, or reopening work, check both directions:
**What does each affected issue wait for? Which result or decision does each dependent need from it?**

- `parent` groups scope without ordering siblings or passing blockers to them. Setting it replaces the old parent.
  Never leave open work under a closed epic; reopen it when reopening its child.
- Use `blocked-by` on the issues that need the result. Keep them blocked until their prerequisites are met.
  Closing as duplicate, superseded, or declined can settle a decision without delivering the result.
- Check for cycles across blockers and parents waiting for children to close. A ready queue can't rule out cycles.
- Preserve scope obligations and references when transferring work. Before removing commitments from the original
  issue, verify the receiving issues and links: every commitment has an owner and the same results still unblock
  the same dependents. On partial failure, keep affected commitments on the original issue and follow the
  [recovery rules](#operate-and-recover).

For example, a CLI release waits for CLI login. If desktop login becomes a sibling under a shared epic, keep the
release blocked by the original CLI task. Blocking it on the epic would add desktop login as a prerequisite.

## Local Execution Plans

If a separate plan applies (e.g. OpenSpec's `tasks.md`), link it from issues when useful. It may own change-local
steps and progress. For a separately tracked result, the plan may track integration, not implementation progress.
Don't mirror checkboxes or let both records control the same work.

Change folders and unchecked steps alone don't warrant issues. Plan readiness, checked boxes, spec sync, and
archival alone neither authorize implementation nor satisfy dependencies or completion conditions.

## Keep Useful Records

- Make the objective, scope, completion conditions, and remaining work clear without chat history. Define local
  terms or avoid them. Revise the body for accepted changes instead of appending versions. Correct errors in editable
  records, including comments and affected summaries, in place. Preserve genuine history and immutable evidence.
- Before pause, handoff, plan retirement, or closure, fill gaps on live owning issues: remaining commitments, partial
  changes, blockers, pending approvals, and agreed delivery steps such as merge or deployment. Keep unfinished work
  open. Distinguish “not attempted” from “attempted, outcome unknown.”
- Link to plans and evidence the next worker can reach. For designs, verification, documentation, data, and audit
  logs, link to the source and repeat at most headline numbers.
- If a needed plan will be inaccessible, share it where permitted or summarize essential remaining work on the issue.
  Before retiring a plan, preserve binding specs and design decisions at their canonical sources. Link to them
  from the issue.
- **What would someone do differently without this detail?** Omit optional detail unless it changes how someone
  resumes, coordinates, verifies, or reopens agreed work using available records. Lead with the result or blocker.
  Include regressions, null results, deferrals, and risks on that basis. Skip routine logs and repeated updates.
  No tracking template or procedure log is required.
- Update only required or actively used signals. For a watched handoff, use `work.attention` on your open issue
  (`stuck` for a blocker, `needs-human` for input or review) and `work.attention_msg` for the reason.

## Operate And Recover

- Confirm the resolved workspace/project and daemon from current evidence before project-scoped reads or mutations;
  reuse that evidence while valid and recheck changed context. For a missing CLI or setup, load and apply
  [Initialization](references/initialization.md); reuse valid bindings. Read `kata quickstart` during initialization,
  for features this skill does not cover, or when installed behavior contradicts it.
- Prefer `--agent`; use `--json` for structured processing. Get syntax, unfamiliar flags, evidence types, and output
  shapes from installed `kata --help` and command `--help`, not memory. Pass titles/bodies literally using documented
  file/stdin inputs or literal-safe quoting/argument arrays; do not expand backticks or `$()` or assume literal `\n`
  becomes a newline.
- Read back only missing or uncertain facts, including relevant concurrent changes. Confirm stored bodies from
  the response or read them back. Verify affected links from sufficient state, not ready queues or partial responses.
- After errors, establish what took effect. `close --comment` can close the issue but fail to post the comment;
  check both. Consult history only to resolve material uncertainty: an open issue may never have closed or may
  have been deliberately reopened. Retry only missing, still-authorized steps. Reuse idempotency keys for the same
  request and check comments before reposting. If state remains unclear or no evidence-backed recovery step remains,
  stop and report the error and pending tracking. A different error alone is not progress.
- Diagnose from observed state; do not invent sleeps, serialize unrelated work, or weaken daemon checks to hide errors.
  `kata delete` and `kata purge` require explicit action-and-target approval.

## Verify And Close

- Check the delivered result against current conditions. Distinguish implementation, verification, publication, and
  tracker state. Recheck material changes, even during presentation edits. A commit, passing test, evidence flag,
  or successful close alone doesn't prove completion. Never close to clear a queue or end a session.
- [Preserve dependencies](#preserve-dependencies) before closing or reopening. Never relax or reclassify unmet
  conditions to close an issue. Close each child when its own conditions are verified, even if the feature remains open.
- Close a parent only after every child is closed or moved out of scope, every required result is verified, and all
  parent conditions, including integration and delivery, are met. If required work remains, keep the parent open,
  label `needs-review`, and state the gap.
- Reopen for unmet original criteria. For new outcomes, follow [Own And Organize Work](#own-and-organize-work).
- Keep the outcome/disposition and useful evidence references visible in an issue comment; reuse an existing current
  summary instead of repeating it. Use `--message` for a brief substantive closure reason identifying scope and
  verification, with task-appropriate evidence in installed-help-supported forms. When adding an outcome comment,
  combine it with closure using `--comment` where supported.
- Report verified external results promptly despite bookkeeping failures. Claim tracker/workflow completion only when
  required tracking is confirmed. Reconcile missing bookkeeping on the owning record; create no issue solely for it.
