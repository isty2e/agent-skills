---
name: likec4-modeling
description: >-
  Author, organize, validate, format, preview, export, and synchronize LikeC4 models with code. Use for `.c4`/`.likec4`
  files, LikeC4 DSL/CLI and diagram exports, and design or implementation in repositories maintaining LikeC4
  architecture models.
license: MIT
---

# LikeC4 Modeling

Model accepted architecture. Keep behavior requirements and change rationale in their owning records; link when useful.
For model or view syntax, read the [DSL reference](references/dsl.md).

## Keep Models In Sync

- Before repository design or implementation, find the project's architecture model roots and configuration, including
  outside `architecture/`, and read affected models and views. Do not infer project use from fixture, reference, or
  archived files alone.
- Keep unapplied proposals out of models of implemented architecture; design-only work does not authorize
  implementation.
- For implementation changes, reconcile affected current models and views with code at their modeled abstraction level
  before implementation review, each coherent commit, and completion. Include shareable model updates with code under
  project policy, refresh tracked diagram exports, and keep local-only material private. Unchanged represented
  architecture needs no model edit.
- Resolve affected discrepancies against accepted architecture, correcting code or models rather than redrawing to
  excuse implementation defects. Report unrelated drift or unresolved architecture decisions rather than guessing.
- To verify implementation sync, compare the architecture shown by affected current models and views with implementation
  and validate affected model roots. Report unchecked parts; do not claim synchronization complete while affected
  discrepancies remain or required checks have not passed.

## Edit The Model

- Follow existing model roots, configuration, and file conventions. Default new models to `architecture/` with
  `specification.c4`, `model/<boundary>.c4`, and `views/<boundary>.c4`. Add deployment files only when modeling
  deployments, and configuration only for needed options or separate LikeC4 projects.
- Split files by responsibility, not PR. Reuse element and relationship kinds unless the model needs a new distinction.
  Keep IDs stable. If an ID, parent, kind, or relationship changes, check references and affected views across files.
  Validation does not catch valid but unintended changes to what a view shows.
- When updating the current model, edit its files directly for Git review. Use `diff` blocks only when an unapplied
  model proposal is useful.

## Use The CLI

Use the project's LikeC4 version, launcher, and configuration. Examples assume `likec4` on `PATH` from the repository
root; adapt model roots and file paths.

- Format touched files: `likec4 format architecture --files architecture/model/jobs.c4`; add `--check` to avoid writes.
- After editing, validate the affected model: `likec4 validate architecture`. Omit `--file` to see broken references in
  untouched files. Validation checks the model and stale manual layouts, not the implementation.
- Browser preview: `likec4 start architecture` runs a local server until stopped.
- Mermaid export: `likec4 gen mmd -o <output-dir> architecture`. Use scratch or CI output unless the repository tracks
  generated diagrams.
- List declared `diff` blocks: `likec4 diff list architecture`. Compare branches with Git.
- Inspect removal without edits: `likec4 safe-delete jobs.recovery --dry-run architecture`.

Check installed `--help` for version-specific flags and the [CLI reference](https://likec4.dev/tooling/cli/) for other
commands. If the CLI is unavailable, report which checks or outputs were not run.

LikeC4 renders `variant sequence` as a sequence; `gen mmd` still exports a flowchart. Write native Mermaid
[`sequenceDiagram`](https://mermaid.js.org/syntax/sequenceDiagram.html) or
[`stateDiagram-v2`](https://mermaid.js.org/syntax/stateDiagram.html) directly.
