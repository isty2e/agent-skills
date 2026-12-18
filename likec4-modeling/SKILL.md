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
For syntax and a worked example, read the [DSL reference](references/dsl.md).

## Show How The System Works

When authoring or synchronizing architecture, give maintainers enough detail to explain the behavior in scope and
locate the code to change before opening it. An accurate map of services and databases can still be too shallow.

- Trace each major operation from entry point to result or effect. Name the responsible components and show what
  crosses each boundary, who decides and who commits the change. Follow the normal path and show where failure,
  retry or cancellation changes the outcome or transfers responsibility.
- For each core domain model, explain its purpose, identity or value semantics, relationships and cardinalities.
  Name the fields that drive behavior and give their types and meaning. Include units, absence, source or derivation
  when they affect interpretation. Show who creates, changes and uses the state, which transitions are allowed and
  what must remain true.
- Ground this detail in code or accepted design. Point to the relevant modules, symbols or schemas for implementation
  and full declarations. Flag missing decisions rather than inventing fields or rules.
- Keep the overview readable. Use focused views of components, domain relationships or interactions for detail.
  Put fields in descriptions rather than making every field a node. Inspect what the intended reader can see in the
  views or exports; an export may omit descriptions or lose step order.

Test the model with a concrete change or event. Could two designs fit it but disagree on what to change, who decides
or what happens next? For example, can a late completion still finish a job after a retry? Show the missing distinction
and its owner. Stop when further detail would not change the answers in scope.

## Keep Models In Sync

- Before repository design or implementation, find the project's architecture model roots and configuration, including
  outside `architecture/`, and read affected models and views. Do not infer project use from fixture, reference, or
  archived files alone.
- Keep unapplied proposals out of models of implemented architecture; design-only work does not authorize
  implementation.
- Keep affected models and views in sync with implementation. Verify before review, commit and delivery; reuse checks
  while their inputs remain valid. Fill gaps in the affected behavior even if the overview stays the same. Leave
  adequate, accurate models alone. Include shareable updates with code under project policy, refresh tracked diagram
  exports, and keep local-only material private.
- Resolve affected discrepancies against accepted architecture, correcting code or models within scope rather than
  redrawing to excuse implementation defects. Report unrelated drift or unresolved decisions rather than guessing.
- To verify sync, trace the affected behavior in code and check that the models and views explain it correctly.
  Validate affected model roots. Report unchecked parts; do not claim synchronization complete while affected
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
