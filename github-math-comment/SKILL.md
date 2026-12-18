---
name: github-math-comment
description: Draft, validate, publish, or edit GitHub issue and pull request comments with TeX. Use when GFM parsing, rendered display math, and posted-body equality must be verified.
license: MIT
---

# GitHub Math Comment

## Draft

Drafting or validation doesn't authorize publication. Keep temporary files outside the repository. On every exit,
remove any you created and check that you added no repository files.

- Use fenced `math` for displays. Inside `$$`, a lone `=` line can turn part of the equation into a Setext heading.
- Balance fences and inline delimiters. Don't count `\left`/`\right` substrings: `\rightsquigarrow` would match.
- For unverified `\operatorname`, use `\mathrm` where semantically appropriate or a target-verified equivalent.
- For scholarly references, apply `scholarly-reference-integrity` separately.

## Check the rendering

For validation or before publishing, use GitHub's Markdown API only if authorized to send the draft. Render
the entire source with `mode: gfm` and the target repository as `context`. Recheck on source or target changes.

Use these checks for both the preview and the published HTML:

- Match the intended headings and the full sequence of display formulas, including repetitions. Require one
  node per `math` block in source order, no extras. Inspect actual markup if `js-display-math` changes.
- Inspect representative formulas in renderer nodes, including inline math when present. For sensitive macros,
  check GitHub's UI or an equivalent client renderer. HTML wrappers alone don't prove support.

## Post or edit

Require authorization for this write and a passing preview. Resolve any delimiter or macro doubts first.
Confirm the issue or PR is still open. For edits, verify the comment ID and stop if the body changed since
drafting. Send the exact checked source via a body file or JSON input, never through shell expansion.

Keep the returned comment ID. If the write response is lost, fetch the edited comment by ID or inspect the
target thread for a new post. Identical text alone can't identify a post. If unsure, report the unknown
outcome and don't repeat the write.

## Verify the published comment

Fetch by comment ID using the endpoint's `full` media type. Require `body` to match the submitted source
exactly, including trailing newlines. Repeat the rendering checks on `body_html` from the same response.

After a confirmed write, retry only failed reads. Report the ID and any mismatch or unverified check.
Correct the existing comment only with edit authority and a fresh preview.
