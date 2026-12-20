---
name: typst-author
description: >-
  Generate idiomatic Typst (.typ), edit and troubleshoot Typst documents or projects, and answer syntax or reference
  questions. Use for Typst creation, compilation, formatting, templates, packages, fonts, or debugging.
---

# Typst Authoring

Generate, edit, and validate Typst. Treat the installed compiler and current official documentation as authority for
version-sensitive behavior.

## Workflow

Check `typst --version` when available. For unfamiliar or version-sensitive behavior, consult matching official
sources when practical. For syntax questions, use `typst eval '<expression>'` or a minimal document if context matters.

For document work:

1. Identify the entry point, imports, fonts, and build options. Preserve project style and keep the visual hierarchy
   clear through consistent headings and spacing.
2. If `typstyle` is available, check each changed file. For status only, use `typstyle --check <file>`. Before
   formatting, inspect `typstyle --diff <file>` instead. Do not reformat untouched code without approval.
3. Build the actual entry point with the project's inputs and options when possible. For a standalone file, use
   `typst compile <input.typ> <output.pdf>`. Inspect warnings even on success.
4. Always visually inspect the rendered output before final delivery. Otherwise, do so when appearance matters
   to the request or changes risk clipping, overlap, or unexpected reflow. For local edits, check affected pages
   and follow any reflow. For new documents or broad changes, sample representative layouts. Extracted text can
   include content clipped from view.
5. Report changes, what you compiled and visually inspected, and any limitations.

## Official Sources

- <https://typst.app/docs/>: rendered tutorial, guides, reference, and changelog.
- <https://github.com/typst/typst/tree/main/docs>: source-level search. Handwritten `docs/content` is supplemented by
  Typst markup in Rust doc comments, so it is not the complete API reference.
- A repository tag matching `typst --version`: version-specific source inspection; do not assume `main` matches.
- <https://typst.app/universe/>: released package names and versions.

Fetch only relevant official pages or paths. Put any useful clone in a temporary workspace outside the project and
remove it afterward unless asked to retain it. Never copy the full documentation into the repository without an
explicit offline-snapshot request.

If official sources are unavailable, use `typst help`, diagnostics, `typst eval`, and minimal temporary compile probes;
label conclusions not checked against the matching version.

## Syntax Guardrails

- Arrays use `(a, b)`; one item requires `(a,)`. Dictionaries use `(key: value)`. Typst has no separate tuple type.
- Content blocks use `[markup]`; code blocks use `{ let x = 1; x + 1 }`.
- Access arrays with methods such as `items.at(0)`, not `items[0]`.
- Use `#` to enter code from markup, not when already in code. A content block switches back to markup even inside
  a function: `#let total(amount) = [Total: #amount]`.
- Use `set` for optional element parameters, show-set for selected elements, and show transformations for structural
  replacement.

```typst
#set heading(numbering: "1.")
#show heading.where(level: 1): set text(fill: navy)
#show emph: it => underline(it.body)

#figure(image("diagram.svg"), caption: [Architecture])
#text()[Section #numbering("1.1", 2, 3)]
#{
  let values = (1, 2, 3)
  values.map(value => value * 2)
}
```

## Projects And Packages

- Split source with `#include "chapter.typ"`; import definitions with `#import "module.typ": name`.
- Use fully versioned Universe imports such as `#import "@preview/package:1.2.3": item`.
- Universe packages download on demand and cache locally. Offline builds require the exact version in cache or a
  configured package path.
- Typst roots constrain project and package file access; inspect compiler options and layout before changing paths.

## Troubleshooting

Read the diagnostic source span and identify the current language mode before changing syntax.

- `unknown variable`: check spelling, imports, scope, and namespace.
- Content/expression error: check for missing `#` in markup or extra `#` in code.
- Array/dictionary error: check parentheses, commas, and `key: value` entries.
- Version failure: compare `typst --version` with the matching changelog or source tag.
- Missing font: inspect `typst fonts`. Fallback may compile but alter metrics, line breaks, and pagination; preserve an
  explicitly requested font, otherwise choose an available substitute or ask rather than silently dropping it.
- Package import failure: verify exact `@namespace/name:version` in Universe, first-download network access or local
  availability, configured package paths, and the full diagnostic. Do not invent versions or assume cache changes fix a
  malformed import.

Do not write LaTeX `\begin`, `\section`, or `\frac`, or invent `tabular`; use Typst elements such as `table`. Also avoid
`[]` arrays or `arr[0]`, content/code block confusion, misplaced `#`, and dropping a namespace without importing its
item. Never claim validation unless the reported command ran.
