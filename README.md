# agent-skills

Agent Skills maintained by [isty2e](https://github.com/isty2e).

## Skills

- [`adaptive-delegation`](adaptive-delegation/) — Choose bounded subagent work, match models to task roles, and revise
  project-local routing; statistics collection is opt-in.
- [`categorical-reasoning`](categorical-reasoning/) — Use category theory to derive interfaces, diagnose information
  loss, and check whether refactoring or optimization preserves behavior.
- [`durable-knowledge`](durable-knowledge/) — Maintain a sparse, portable Markdown knowledge base
  with human review, optional Obsidian views, grounded paper notes, and bounded recall.
- [`github-math-comment`](github-math-comment/) — Draft and verify GitHub comments with display math while checking
  GFM heading corruption, macro compatibility, and rendered-structure parity.
- [`https-throttle`](https-throttle/) — Limit aggregate receive bandwidth for proxy-aware HTTPS commands with a
  rootless authenticated localhost proxy.
- [`jujutsu`](jujutsu/) — Use jj in jj-managed repositories, track new files explicitly, maintain change stacks,
  and run existing pre-commit hooks against the current change.
- [`kata-task-management`](kata-task-management/) — Track work that needs continued management with Kata; split growing
  work into bounded units, hand off plans, and handle issue completion and recovery.
- [`likec4-modeling`](likec4-modeling/) — Organize, edit, and validate LikeC4 models, preview diagrams in a browser, and
  export Mermaid for review.
- [`public-repo-docs`](public-repo-docs/) — Draft or audit public package and repository documentation for reader value,
  public support, practical setup, and coherent organization without prescribing headings or file layouts.
- [`research-steering`](research-steering/) — Choose research directions under real constraints, revise explanations
  as evidence changes, and probe blind spots shared by competing approaches.
  Effectiveness has not been evaluated.
- [`review-with-subagents`](review-with-subagents/) — Divide review questions among subagents, coordinate shared
  checks, recover missing coverage and reconcile findings using the host's delegation tools.
- [`security-audit`](security-audit/) — Audit a repository or diff on explicit request, triage findings, or verify
  fixes without changing the original. Static by default; authorized tests run only in an isolated copy.
  Includes resumable records and local reports. Adapted from OpenAI Codex Security.
- [`typst-author`](typst-author/) — Create, edit, troubleshoot, and validate Typst documents using authoritative
  upstream references and local compiler checks.
- [`wedow-ticket`](wedow-ticket/) — Identify and operate wedow/ticket safely across shell quoting, ticket IDs,
  dependency direction, JSONL, plugins, and noninteractive edits.

Each skill directory contains `SKILL.md`, a license, and any supporting assets, scripts, or documentation required by
that skill.

Replace `categorical-design` with `categorical-reasoning` in installation lists, paths, and saved prompts.
The new guidance no longer requires an explicit request to use the skill.

If upgrading from `pi-subagent-review-process`, update the installed skill name, source path and instructions that
invoke it together. `review-with-subagents` replaces the Pi-specific workflow; it doesn't run the old packet generator
or report gate.
