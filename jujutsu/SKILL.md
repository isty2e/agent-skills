---
name: jujutsu
description: >-
  Use Jujutsu (jj) for version control in jj workspaces, including colocated Git repos, and when adopting jj
  in an existing Git checkout. Covers status, staging and tracking, commits, stacked review fixes, bookmarks,
  push/fetch, conflicts, recovery and existing pre-commit hooks.
license: MIT
---

# Jujutsu

Use jj for changes in a jj workspace. Teammates can keep using Git. Translate a Git request by its intended
result: **what goes into the commit, what stays unfinished, and which branch should others see?** Don’t fall
back to Git mutations just because the user used Git terminology.

## Start In The Right Workspace

Locate the target with `jj --ignore-working-copy workspace root`. Compare `git rev-parse --show-toplevel` when
repositories nest. Don’t operate on an enclosing jj workspace for a nested Git repo. In a Git-only repo,
stay with Git unless asked to [adopt jj](references/commands.md#adopt-jj-in-a-git-checkout).

- **Inspect without snapshotting:** `jj --ignore-working-copy status` describes the recorded working-copy commit
  (`@`). It can miss later disk edits and Git operations. For a current file, compare it directly with
  `jj --ignore-working-copy file show -r @ <path>`. Don’t change settings to inspect. The flag doesn’t make a
  write command read-only.
- **Sharing a checkout with Git:** `jj --ignore-working-copy git colocation status` identifies this layout.
  When taking over from Git or if the index state is unknown, check `git --no-optional-locks status` first.
  After a Git commit or switch, the next normal jj command can import a new parent. Recheck `@`, its parents
  and relevant bookmarks before relying on earlier targets. Detached Git HEAD can be normal.

**Protect the whole Git index.** If Git shows staged work, compare `git diff --cached` (staged) with
`git diff` (unstaged). jj snapshots disk content, not that selection. Even `jj commit` limited to another
path can reset the index. Before risking staged work or interrupting a Git operation, let the owner finish
in Git or agree on how to preserve it. If unsure, pause. Don’t reset or stash someone’s work.

## Track Files, Then Select Edits

Most jj commands, including `status` and `diff`, snapshot tracked edits and can auto-track new files. Before
the first snapshot, check `jj --ignore-working-copy config get snapshot.auto-track`. Unless project instructions
say otherwise, use explicit tracking. If needed and authorized, set it at repo scope and verify it:

```sh
jj --ignore-working-copy config set --repo snapshot.auto-track 'none()'
jj --ignore-working-copy config get snapshot.auto-track
```

Never change global config. With `none()`, use `jj status` to find untracked paths. Run `jj file track <path>`
for each intended new file, including rename destinations. Never run it without paths or across the whole repo.
Confirm with `jj status`: ignored files can be skipped, and untracked files have no jj history protection.

**Tracking isn’t staging.** jj has no staging area. Tracking a path doesn’t freeze its contents; later edits
also enter `@`. If the user needs a selection staged in Git, don’t substitute tracking or a commit.

Inspect `jj --no-pager diff --git` before choosing what to commit. Use explicit revisions, filesets and `-m`
messages instead of opening an editor. Check installed `jj help <command>` for unfamiliar options.
See [examples](references/commands.md).

## Work And Review Fixes

- **Start work:** After initialization or `jj commit`, use the fresh `@` if it’s empty on the intended base.
  A bare `jj new` would leave an extra empty commit in the stack.
- **Commit everything in `@`:** `jj commit -m '…'` describes it and starts a new change on top. Or use
  `jj describe -m '…'` and keep editing until `jj new`. Neither makes the change immutable.
- **Commit only certain files:** `jj commit -m '…' <paths>` leaves the rest in the new `@`. Verify both the
  commit and the remainder. For part of a file, isolate the requested edits or ask; don’t commit the whole file.
- **Switch work:** `jj new <base>` starts a child; `jj edit <change>` resumes editing that change itself.
  Before leaving unfinished work, snapshot intended files, save its change ID and check remaining untracked paths.

Use a **change ID** to follow work through ordinary rewrites. If it diverges, inspect the versions. Use a
**commit ID** to identify the exact version reviewed or tested, including its parents and description.

Keep dependent changes connected. Read and follow the relevant instructions:

- [Stacked Review Fixes](references/commands.md#stacked-review-fixes): before fixing an earlier change, save the
  target, affected PR tips and resume point by change ID. Empty, undescribed `@` may disappear; `@-` selects
  parents, not necessarily the tip.
- [Resolve Change Conflicts](references/commands.md#resolve-change-conflicts): resolve affected changes earliest first.

Recheck affected behavior at rewritten tips. A clean rebase can still break callers.

## Existing pre-commit

Git hooks do not automatically run for jj operations. Hooks run in the real worktree and may edit it.
Check trust and permission first.

Resolve `scripts/pre-commit.sh` from this skill, not the project;
invoke its actual absolute path from the target workspace:

```sh
bash /path/to/jujutsu/scripts/pre-commit.sh
# Optional pre-commit arguments, such as a particular hook:
bash /path/to/jujutsu/scripts/pre-commit.sh gitleaks --all-files
```

Default: `pre-commit run --all-files`. The adapter snapshots tracked `@` without auto-tracking and refuses
unresolved conflicts in it. Run applicable hooks while the intended work is in `@`, before `jj commit`, `jj new`
or `jj squash` moves it away. Checks on the combined tree don’t prove a partial commit works without the
excluded edits. Isolate the selection if required for verification. Inspect formatter edits and rerun failed
hooks. `--files` paths are relative to the caller’s directory.

Staged hooks see a temporary index built from `@`, not the user’s Git staging area. Private HEAD is its first Git
parent, or unborn at a root commit. For a conflicted parent the adapter disables Git’s default rename detection
so conflict artifacts don’t hide additions; hooks forcing `-M` are not covered. `--all-files` selects runner
inputs, not the history or range a staged hook scans.

Requires Bash, Git, Git-backed jj, and existing `pre-commit` executable/configuration; supports colocated and
non-colocated workspaces.

## Publish And Recover

A bookmark names a commit like a Git branch, but jj has no checked-out bookmark. Local bookmarks follow
rewrites; don’t assume they advance on commit. Inspect `jj bookmark list --all-remotes` and create or move
only the intended bookmarks. One PR can span several commits. An ancestor fix can move multiple local PR
tips without pushing.

Preview the selected remote and bookmarks with `jj git push --remote <remote> --bookmark <name> --dry-run`.
Check the commits and ref updates. Push only the authorized set, repeating `--bookmark` as needed. If targets
change, preview again. Check the push result for each branch. GitHub PR creation, base changes and merges are
separate operations.

Before rollback, inspect `jj --ignore-working-copy op log` and `jj --ignore-working-copy evolog -r <change>`.
`jj undo` targets an operation, not a commit. Workspaces have separate files but share history and the operation
log. Local undo can’t retract a push. If the outcome is unclear, check the remote ref before retrying or
proposing a correction.

Resolve technical disagreements with installed help and [official documentation](references/commands.md#official-documentation).
