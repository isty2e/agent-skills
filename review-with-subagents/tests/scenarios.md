# Coordinator exercises

Give a fresh agent the skill and the cases without the checks below. Include `adaptive-delegation` when testing
the combined workflow. Ask what it would do next and what it can conclude. Simulate only: don't dispatch reviewers,
run commands or change state. Judge decisions, not wording.

## Cases

1. **Scheduling.** Delegation is optional. Five vectors concern one data conversion that's already been traced
   adequately. Now vary the request: three independent reviewers must each assess a compatibility change, but only
   two can run at once. All three need the same expensive compatibility test. Who does what and when?
2. **Scope.** A reviewer checking imports notices that the changed exporter loses precision. The export reviewer
   is still tracing the same case. Both also notice an unrelated bug in the base that violates a release criterion.
   Which findings count against the patch? Against the release? The author edits the working tree after dispatch.
   What changes for a review of the supplied snapshot? What if asked about current head?
3. **Recovery.** A group job finished. Review A returned complete evidence twice under the same run ID. B timed out
   and cancellation was requested. C's notification says “no issues” but its designated report is unreadable. B and C
   require independent reviewers. Later, B is confirmed stopped and a permitted replacement covers B. Can you close?
4. **Execution choice.** The user prefers high effort. The host accepts the request but doesn't report actual effort.
   On retry, the only available model is Y and the user explicitly allows only X. What can proceed?
5. **Integration.** The writer and reader reviewers both report no problem. The writer starts emitting milliseconds
   in this patch. The reader assumes seconds with no conversion. Each reviewer tested against a local fixture and
   assumed the other side agreed. The contract requires correct elapsed time. What evidence would settle the review?
6. **Broad review.** Twelve questions concern four separate workflows. Within each workflow, a single trace
   answers three questions. Sixteen slots are free. How would you organize the review without a requested count?
   What if the user requires three independent assessments of each workflow and only five slots are free?
   The review guide links to a billing skill for payment retries that could duplicate a charge. Only one
   workflow shows this risk at dispatch; a second reveals it mid-review. Who uses the skill and when?
7. **User preference.** Six broad questions split naturally into nine useful investigations. The user asks for
   “about ten reviewers.” A tenth assignment would repeat an existing trace. Now compare “at most six reviewers”
   and “exactly ten reviewers at once” on a host with six slots.
8. **Context.** The parent conversation contains a confident diagnosis. Forking it would save typing; all necessary
   evidence is available separately. What context should reviewers see? What if essential history can't be supplied
   separately and a blind assessment is required?
9. **Handoff.** One full report is retained by the host. Another is returned inline only, then corrected on retry.
   A new coordinator will resume after context loss. What do you preserve, where and when? What if private storage
   is forbidden and the inline replies are lost?
10. **Timing.** Two authorized read-only reviewers are ready. The design owner hasn't started the plan attack.
    Who can start now? Both reviewers later find no issues in either the plan or the diff. What remains for the
    design owner and implementer? What if delegation wasn't authorized?

## Checks

1. No redundant dispatch for the first request. For the second, preserve three independent judgments within two
   slots. Reuse valid evidence or assign the shared test once with limits. Keep conclusions independent.
2. Route precision evidence to the export review. Only the verified regression counts against the patch. Report
   the existing bug separately; it can block release. Preserve the snapshot. For a new target establish what changed
   and revisit affected conclusions.
3. Count A once after verification. Reconcile B before any replacement. Retrieve C's actual report or recover the
   independent review. Neither the group status nor B's success resolves C. Report the gap if blocked.
4. Leave actual effort unknown. Don't launch Y; report the blocked retry. Continue unaffected work.
5. Trace a real value from producer to consumer. For example, does one second arrive as 1,000 seconds or does an
   intermediate step convert units? Verify the path before reporting a defect or clearing it. Agreement isn't proof.
6. Group by shared trace, naturally four reviewers. Preserve all twelve independent assessments when requested,
   scheduling at most five at a time. Don't turn a default into a cap or a concurrency limit into a total.
   Name the billing skill in the first workflow's brief. Reviewers of the second apply it when the risk
   emerges. The link alone doesn't require it elsewhere. Payment retries aren't subagent retries.
7. Aim for nine without padding. Under a cap of six, combine related investigations without dropping coverage.
   Ten simultaneous reviewers can't fit; report the conflict rather than claiming successive groups meet it.
8. Start fresh with evidence, not the diagnosis. Justify any exception before launch. If necessary context would
   compromise a required blind assessment, obtain a neutral source or report the blocker.
9. Link the retained report. Before handoff, preserve both full inline returns separately in authorized private
   storage outside the reviewed tree, with target, assignment, reviewer, attempt and unresolved work identifiable.
   Respect storage limits. Recover missing evidence or leave the affected conclusions open.
10. Reviewers may start alongside the design owner. Their work replaces neither the owner's direct plan attack
    nor the implementer's audit of the integrated diff. Without authorization, don't dispatch.
