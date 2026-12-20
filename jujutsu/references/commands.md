# jj Command Reference

Check installed `jj help <command>` for version-specific options. Replace angle-bracket placeholders.
Start with the [workspace and index checks](../SKILL.md#start-in-the-right-workspace). Unless noted, choose the
command for the task rather than running a whole block.

## Adopt jj In A Git Checkout

Start at the Git root. Check `git --no-optional-locks status` for the branch, pending operations and local
work, including untracked files. Protect staged changes before initialization. Check compatibility if the
checkout relies on Git-specific features such as filters or submodules.

With approval to colocate and use explicit tracking, run this sequence:

```sh
jj --config 'snapshot.auto-track="none()"' git init --colocate
jj --ignore-working-copy config set --repo snapshot.auto-track 'none()'
jj --ignore-working-copy config get snapshot.auto-track
```

The first override keeps untracked files out of the initial snapshot only. Edits to tracked files can enter
`@`. Once `none()` is effective, compare `jj status` and `jj bookmark list` with the original Git state.
When `@` has one parent, Git HEAD normally points to it. On a clean branch, edit the empty
`@` directly; skip `jj new`. Git tools share the files and local refs. Other clones need no setup.

When handing work back to Git, check `git --no-optional-locks status --branch` and the intended local branch
tip. For example, after `jj commit`, a new empty `@` can sit above the finished work while Git HEAD is
detached. If `@-` is the verified tip for a new branch, `jj bookmark create topic -r @-` names it. This
doesn’t check out `topic` in Git or push it.

## Inspect And Select

In a colocated checkout, `MM file` in Git’s short status means a tracked file has both staged and unstaged edits.
`jj commit -m '…' file` takes the disk version. If the disk version matches HEAD, `jj diff` can even be clean
while the index still holds work. Conversely, Git can show unmerged entries from jj conflicts. Check the jj
graph before diagnosing an interrupted Git merge.

With snapshotting allowed and tracking configured:

```sh
jj status
jj --no-pager log
jj --no-pager log -r 'trunk()..@'
jj --no-pager diff --git
jj --no-pager show <change>
jj show --no-patch -r @ -T 'change_id'
jj show --no-patch -r @ -T 'commit_id'
```

Shell-quote revsets. `X-`/`X+`: parents/children; `::X`/`X::`: ancestors/descendants including X; `X..Y`: ancestors of Y
minus ancestors of X; `X::Y`: X-to-Y paths, inclusive. `mutable()`: mutable changes; `conflicts()`: conflicted changes.
Help: `jj help -k revsets`. Default `jj log` is filtered; `-r '::@'` shows ancestry. `trunk()` is repository-configured;
built-in fallback can be `root()`, so `trunk()..@` then includes all history.

For a Git-style `git diff main...topic` with a single merge base, compare from that base:
`jj diff --from 'fork_point(main | topic)' --to topic`. Comparing the two tips directly also includes changes
unique to `main` if it moved ahead.

## Files And Changes

```sh
jj file track path/to/new-file
jj file untrack <path>
jj file list
jj describe -m 'Describe the current change'
jj commit -m 'Describe and advance to a new change'
jj commit -m 'Commit only the selected file' path/to/file
jj new <base>
jj edit <change>
jj split path/to/component -m 'Describe the selected part'
jj squash --into <destination> --use-destination-message path/to/component
jj absorb
jj restore <path>
jj abandon <change>
```

`file track` skips ignored paths; confirm with `jj status`. Do not use `--include-ignored` to import private files.
Under `none()`, `file untrack` keeps disk files without auto-retracking. `restore`: reset selected file contents;
`abandon`: remove change and rebase descendants. Inspect selected-operation results/remainders.
`squash`: normally abandons emptied source, may replace `@` with a new empty commit; do not assume `@`
still names the source. `absorb`: can leave unassignable changes in `@`.

## Stacked Review Fixes

1. Inspect `jj --no-pager log`. Save change IDs for the target, actual PR tips and work to resume, plus
   exact commit IDs for comparison.
2. `jj new <target-change>`; make the fix and explicitly track new paths. Inspect and run applicable checks
   before folding the fix.
3. `jj squash --into <target-change> --use-destination-message` keeps the destination description. Descendants
   rebase and local bookmarks follow.
4. Inspect `jj log -r 'roots(conflicts() & <target-change>::)'` and [resolve affected conflicts](#resolve-change-conflicts).
5. Inspect rewritten tips. After resolving conflicts, compare `jj diff --from <old-commit-id> --to <tip-change-id>`.
   An empty diff doesn’t establish unchanged parents or patch scope. Reuse checks only if inputs and scope still
   match; recheck affected behavior and required exact-revision gates.
6. Resume with `jj edit <saved-work-change>` or start a child with `jj new <updated-tip>`.

Identify where each fix belongs even with alternatives: `jj edit <target>` mixes original and new edits in the diff;
`jj absorb` can distribute fixes to mutable ancestors. Inspect its destinations and the remainder in `@`.

To advance the base, inspect `jj log -r '(<new-base>..<stack-tip>)::'` before `jj rebase -b <stack-tip> -o <new-base>`.
The branch selection can include side branches descending from the same commits.

Immutability: `immutable_heads()`, not push alone. Do not bypass an immutable boundary to make an example work.

## Resolve Change Conflicts

Resolve only this task’s affected changes, earliest first. Prefer a child over editing a conflicted revision directly:
`jj new <conflicted-change>`, resolve markers, check the resolved child, then
`jj squash --into <conflicted-change> --use-destination-message`. Repeat until the changes you will resume or
publish are conflict-free.

## Bookmarks And Remotes

```sh
jj bookmark list --all-remotes
jj bookmark create <pr-name> -r <pr-tip>
jj bookmark move <pr-name> --to <pr-tip>
jj bookmark track <name> --remote <remote>
jj git fetch --remote <remote>
jj git push --remote <remote> --bookmark <a> --bookmark <b> --dry-run
```

`topic` is the local bookmark; `topic@origin` is the last known remote position. Fetch can move or conflict
tracked local bookmarks. Inspect the graph before deciding whether to rebase. Tracking doesn’t select the push
remote. Resolve bookmark conflicts to the intended version, then preview again. Remove `--dry-run` only for
the approved updates.

## Workspaces And Recovery

```sh
jj workspace list
jj workspace add ../another-workspace -r <base>
jj workspace update-stale
jj --ignore-working-copy op log
jj --ignore-working-copy evolog -r <change>
jj undo
jj op revert <operation>
jj op restore <operation>
```

Stale workspace: inspect pending work; follow `jj help workspace update-stale`. `jj workspace forget` leaves
files; `jj workspace remove` deletes them. For recovery, preview a past state with `jj --at-op=<operation> log`.
`op revert` reverses one operation; `op restore` can undo all later operations, including bookmark moves.
`jj undo` refuses another workspace’s operation by default. Undoing a push leaves the remote update intact and
may cause conflicted bookmarks.

## Official Documentation

- [Working copy and tracking](https://docs.jj-vcs.dev/latest/working-copy/)
- [Bookmarks](https://docs.jj-vcs.dev/latest/bookmarks/)
- [Configuration](https://docs.jj-vcs.dev/latest/config/)
- [Resuming an earlier change](https://docs.jj-vcs.dev/latest/FAQ/#how-do-i-resume-working-on-an-existing-change)
- [Git compatibility](https://docs.jj-vcs.dev/latest/git-compatibility/)

Snapshot/temporary-index approach: informed by
[Carbon's adapter](https://github.com/carbon-language/carbon-lang/blob/80a4a4d0052e4cc2e8b2fd99d28cd1d2793d8758/scripts/jj_prek.sh).
