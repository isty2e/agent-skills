---
name: public-repo-docs
description: >-
  Draft or audit public package/repository docs: READMEs, installation, usage. Check each paragraph and sentence for
  reader value, public support, instruction accuracy, and coherent organization without imposing fixed headings or
  extra files.
license: MIT
---

# Public Repository Documentation

Report findings by default; edit on request. Inspect the document, package, workflows, and linked docs as needed
to verify claims. Exclude code comments, docstrings, agent instructions, private plans, and PR narratives.

## Preserve What Readers Need

Work backward from what users, adopters, or contributors need. For each paragraph, then each sentence, ask:
**If we cut or move this, what becomes harder to understand, decide, or do at this point?**

When advice differs by circumstance, can readers tell which applies before acting? If only upgrades from 1.x
overwrite settings, “back up if needed” doesn't say who is at risk. Name the affected versions before the command
and link to the backup procedure.

At each entry point, keep the warning or condition readers need to choose safely. If they can reach a shared
procedure before acting, link to it rather than repeating every step. Keep actionable setup, usage, compatibility,
security, troubleshooting, and migration guidance.

Drop development diaries, review chronology, internal test reports, abandoned options, and agent bookkeeping.
Preserve constraints that still apply. Put relevant history in release notes or changelogs.

## Match Claims To Evidence

Distinguish **what the code implements, what readers install, and what maintainers support**. A flag on `main`
may be absent from the published CLI. A successful run doesn't establish a support promise.

Check claims against public code, published artifacts, or primary docs for the version and installation path
described. Source or artifacts in the same public change can substantiate that change. New promises need
maintainer authority. Omit claims based only on private evidence or obtain public support before publication.

Never expose names, paths, or contents of private or local-only files and directories, non-public tracker IDs,
private evidence, or session details. Relevant public paths and shipped examples are fine. Link public issues
only to explain behavior or changes that matter to readers. Never cite a source that doesn't support the claim.

## Organize By Reader Intent

A README can guide readers through an exercise, help them complete a task, point to reference material, or
explain why something works. Keep each section's purpose clear. Separate mixed purposes when that helps
navigation, without prescribing headings or files. Link to canonical details.

Lead a README with what the project does, why it's useful, and a short installation path or first useful entry
point for non-installable projects. A small example and guide links can follow. Don't lead with long catalogs.

Give copyable commands for a supported environment. Distinguish alternatives. Put prerequisites and safety
warnings before affected commands. Verify package names, commands, flags, and paths against the supported
distribution. Never present placeholders as runnable.

## Check And Report

Trace each consequential procedure from the stated prerequisites. Does each step produce what the next requires?
How can readers tell they reached the intended result? Run examples when safe and practical; distinguish checked
from unexercised examples. Add no prose-assertion tests or scripts solely to police wording.

- **Audits:** Check consequential links, including existing ones. Report each issue's location, reader impact,
  and a proposed addition, cut, move, or rewrite. Skip per-sentence scores.
- **Edits:** Preserve supported contracts and state material facts left unverified. Without an audit, check
  changed links.
