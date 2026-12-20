---
name: likec4-modeling
description: >-
  Model architecture in LikeC4 and sync it with code. Use for `.c4`/`.likec4` files, LikeC4 DSL/CLI (organize,
  format, validate, preview, export) and design or implementation in repos maintaining LikeC4 models.
license: MIT
---

# LikeC4 Modeling

Record accepted architecture in the LikeC4 DSL. Use prose for context and navigation, not as a second source.
Keep behavior requirements and change rationale in their owning records; link when useful.
For syntax and a worked example, read the [DSL reference](references/dsl.md).

## Show How The System Works

Write and sync models so maintainers can explain behavior in scope and locate code to change before opening it.
An accurate map of services and databases can still be too shallow.

- Trace each major operation from entry to result or effect. Show responsible components, what crosses each boundary,
  who decides and who commits. Cover normal flow and changes to outcomes or responsibilities on failure, retry or
  cancellation.
- Explain each core domain model's purpose, identity or value semantics, relationships and cardinalities. Describe
  behavior-driving fields: names, types, meaning and, where relevant, units, absence, source or derivation. Show who
  creates, changes and uses state, allowed transitions and invariants.
- Ground details in code or accepted design. Point to modules, symbols or schemas for implementation and full
  declarations. Flag missing decisions; don't invent fields or rules.
- Keep the overview readable. Focus views on components, domain relationships or interactions. Put fields in
  descriptions rather than making each a node. Model standing dependencies as relationships. Use dynamic views
  when step order matters.

Test the model with a concrete change or event. Could two designs fit but disagree on what to change, who decides
or what happens next? For example, can a late completion finish a job after a retry? Show the missing distinction
and its owner. Stop when more detail wouldn't change answers in scope.

## Keep Models In Sync

- Before repo design or implementation, find model roots and config even outside `architecture/`. Read affected
  models and views. Fixtures, reference files or archives alone don't establish project use.
- Keep unapplied proposals out of models of implemented architecture. Design alone doesn't authorize implementation.
- Sync affected models and views with code. Fill behavior gaps and correct stale claims even without overview changes.
  Trace moved or retired responsibilities through elements, descriptions, relationships and dynamic steps. What does
  each affected detail still explain or help locate? Leave adequate, accurate models alone. Include shareable updates
  with code per project policy; keep local-only material private.
- Resolve discrepancies against accepted architecture. Fix code or models in scope; don't redraw to excuse defects.
  Report unrelated drift (including stale layouts) separately. Flag unresolved decisions; don't guess.
- Trace affected behavior in code. Check model and view explanations, including names and paths in descriptions.
  Verify each affected view's elements, relationships and interaction order against its purpose. Read the DSL.
  If unclear, inspect resolved view data where available. Preview only under the visual check rules below.
- Format touched files and validate affected model roots.
- Verify before review, commit and delivery; reuse checks while inputs remain valid. Report unchecked parts.
  Don't claim sync with unresolved discrepancies in scope or unmet required checks.

## Edit The Model

- Follow existing roots, config and file conventions. New models: default to `architecture/` with `specification.c4`,
  `model/<boundary>.c4`, `views/<boundary>.c4`. Deployment files only for deployments; config only for needed options
  or separate LikeC4 projects.
- Split files by responsibility, not PR. Reuse element and relationship kinds unless new distinctions require otherwise.
  Keep IDs stable. Changed ID, parent, kind or relationship? Check references and affected views across files;
  validation misses valid but unintended changes to what a view shows.
- Edit current model files directly for Git review. Reserve `diff` blocks for useful unapplied model proposals.

## Exports And Visual Checks

Skip both by default. Decide separately:

- Generate requested or project-required exports; refresh affected tracked ones. Verify required content and order.
  Formats can lose descriptions or step order. Choose a suitable format; flag conflicts with a required one.
  Name the source view in hand-written derivatives and update them when it changes.
- Inspect affected renderings in these cases; otherwise skip previews and visual checks:
  - User or project calls for a preview or visual check
  - For diagrams readers rely on: new diagram or changed visible content or layout
  - Concrete risk of unreadability or misinterpretation
  - A required decision needs visual evidence

Stop when the result serves its purpose. No unrequested layout polish.

## Use The CLI

Use the project's version, launcher and configuration. Examples assume `likec4` on `PATH` at repo root.
Adapt model roots and file paths.

- Format touched files: `likec4 format architecture --files architecture/model/jobs.c4`; add `--check` to avoid writes.
- After edits: `likec4 validate architecture` on affected roots. Omit `--file` to catch broken references in untouched
  files. Checks model and stale manual layouts, not implementation.
- Browser preview: `likec4 start architecture` runs a local server until stopped.
- Mermaid: `likec4 gen mmd -o <output-dir> architecture`. Use scratch or CI output unless the repo tracks
  generated diagrams.
- List declared `diff` blocks: `likec4 diff list architecture`. Compare branches with Git.
- Inspect removal without edits: `likec4 safe-delete jobs.recovery --dry-run architecture`.

Check installed `--help` for version-specific flags, [CLI reference](https://likec4.dev/tooling/cli/) for other
commands. CLI unavailable? Report which checks or outputs didn't run.

`variant sequence`: sequence in LikeC4, flowchart via `gen mmd`. For native Mermaid write
[`sequenceDiagram`](https://mermaid.js.org/syntax/sequenceDiagram.html) or
[`stateDiagram-v2`](https://mermaid.js.org/syntax/stateDiagram.html) directly.
