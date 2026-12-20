---
name: review-with-subagents
description: >-
  Organize or resume an authorized review with managed subagents. Divide questions among reviewers, avoid competing
  work, recover missing coverage and reconcile findings. Not for solo review or requests to independent peers.
license: MIT
---

# Review with subagents

Managed subagent reviews only, not solo reviews or requests to independent peers. Delegate only when authorized,
using the host's tools. Follow the governing review method. With agent-commons, load and apply
`design-and-code-review` and `verification-before-completion`. Use `adaptive-delegation` where applicable.

The design owner attacks the plan directly. Read-only reviewers may join from the start. The implementer audits
the integrated diff directly. Reviewers replace neither pass.

## Divide the work

Pin the decision and review target, including relevant local changes and new files. Share the same snapshot or
verifiable revision with everyone. Never substitute a later checkout.

Group related questions by the paths or evidence they share. Vectors guide coverage, not staffing. Files can
overlap. Reuse existing work and route new leads to ongoing investigations. Repeat a trace only for a distinct
purpose, such as an independent assessment. The coordinator covers gaps and interactions.

Aim for **2–6 reviewers** by default. Honor requested counts and limits, treating approximate counts as flexible.
Don't invent work or drop coverage. Run independent assignments together within budget and capacity. Distinguish
total from simultaneous counts; flag conflicts before dispatch.

## Brief reviewers

**Start each reviewer with fresh context** to avoid anchoring. Justify any exception before dispatch: what essential
history can't the brief convey? Give independent reviewers the requirements and evidence without your hypotheses or
other reviewers' conclusions. Preserve required blind passes.

- Specify the assignment, neighboring work, target, contracts, exclusions, depth and where to return reports
  and blockers. Name skills already required for this assignment. Reviewers apply others as triggered within
  scope, not on mention. They stay read-only within named sources. No publication or further delegation.
- Request the specified model, provider and effort even on retries. Report deviations. If the host can't confirm
  a preference, leave it unknown. Stop affected work if a hard restriction can't be met.
- Reviewers run tests or checkers only with explicit assignments and limits. Assign shared checks once. Restrict
  probes if combined load is unclear. Consolidate optional probe proposals from final reports.
- Even with no findings, return paths checked, evidence, dependencies on other work and gaps. For each finding give
  location, trigger, expected and actual behavior, impact and counterevidence.

## Collect reports

Keep each full report retrievable through synthesis and handoff. Prefer host-retained results. For transient replies,
the coordinator saves each separately in approved private storage outside the reviewed tree. If storage isn't allowed,
reconcile while available and flag any handoff gap. Keep the target, assignment, reviewer, attempt and open gaps
with each report or its link.

- Read the full result designated by the host, not a preview. Match it to the assignment and attempt. Report
  mismatches. Don't credit missing, rejected or misattributed reports. Duplicate notices count once.
- Before reassigning, confirm the original run stopped. Silence, a cancellation request or a finished group job
  isn't confirmation. Stay available and work on independent questions.
- Report failures. Check for shared causes, retain unaffected evidence and recover only gaps within retry limits.
  On resumption, verify the reports are still available and applicable. Don't replace required independent reviews
  with your own judgment.

## Reconcile and report

The coordinator assesses every candidate. Trace material claims to source and consumer, test contrary explanations
and check assumptions between assignments. Two reports citing the same test aren't independent confirmation.

Recheck the original scope and target. Don't close with active or unaccounted runs, pending messages, missing
coverage or unresolved material leads. If blocked, report the gaps, how to close them and which conclusions remain
open. Revisit affected conclusions, including dismissals, even if new evidence arrives after reporting.

Give one report. Merge duplicates by cause and failure, preserving distinct impacts and owners. Only verified
findings within the **requested decision's scope** count against approval. Report unrelated findings separately.
An existing defect can block a release without being a regression in the patch. Review completion grants no approval.
