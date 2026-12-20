## Delegation

When dividing substantive work, consider independent tasks for managed subagents. For such candidates, before dispatch,
on returned/failed/cancelled subagent work, or when reviewing subagent experience, load and apply `adaptive-delegation`
without another request. Direct execution remains valid; activation is not a spawn quota.

Project hints, when useful, belong in project-root `.agents/delegation.md` unless these instructions name another file.
The parent may create/update it within repository write policy without per-run reapproval. Preserve human hints and
legacy records; its absence is not a launch blocker.

- Compare delegation's whole-task burden with direct work. The parent retains scope, decisions, checking, integration,
  and acceptance; respect existing parent-only duties, permissions, and budgets.
- Prefer read-only work. Keep implementation with the parent by default; delegate bounded implementation when its
  expected benefit outweighs verification, integration, and likely rework.
- Use `adaptive-delegation` to choose model and effort per assignment within the parent's provider by default.
  Apply its model starting points when local guidance is insufficient. Respect explicit pins, tool and write
  permissions and budgets. Reuse applicable approved profiles.
- Execute through the native harness. Check returned evidence and account for each child as completed, stopped, or
  explicitly handed off. Unknown execution state is unresolved; cancellation requests do not prove termination.
- Keep execution status, original output quality, actual use, and delegation usefulness distinct. Favorable output alone
  establishes neither final task acceptance nor savings.
- Follow the skill's opt-in collection rule: by default, delegation needs no recorder calls, telemetry lookup, statistics
  file setup, or recording-reference load. Existing tools and records remain available for explicitly requested
  collection or record maintenance; only the recorder edits its managed block.
- Review hints when evidence warrants it, not after every run. Publication, shared-skill updates, permission changes,
  and weaker acceptance need separate authority.
