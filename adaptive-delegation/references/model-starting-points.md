# Model Starting Points

Apply the [selection rules](../SKILL.md#2-resolve-the-execution-choice) first. These are starting choices within
the selected provider, not benchmark results or fallback routes. IDs are examples: resolve the exact model and
supported effort on the host. Matching effort labels don't imply equal compute or quality.

## OpenAI and Gemini

| Assignment | OpenAI | Gemini |
| --- | --- | --- |
| Simple lookup or fact check | `gpt-6-luna` `medium` | `gemini-4-hydrogen` `medium` |
| Document check or bounded investigation | `gpt-6-luna` `high` | `gemini-4-hydrogen` `medium` |
| General code review | `gpt-6.1-terra` `xhigh` | `gemini-4-hydrogen` `high` |
| Complex contracts, design or diagnosis | `gpt-6.2-sol` `high` or `xhigh` | `gemini-4-neon` `high` |
| Hardest reasoning or review | `gpt-6.3-astra` `medium` or `high`, or `gpt-6.2-sol` `xhigh` | `gemini-4-neon` `xhigh` |

For a specified reproduction against a known reference, consider Luna `xhigh`. Reserve `max` for justified,
budgeted work. Don't pool reproduction and open review results to rank models.

For the hardest OpenAI tasks, weigh Astra against Sol under the active plan. Astra may cost less if it saves
enough retries or repair. Check [included usage and paid rates](https://learn.chatgpt.com/docs/pricing) separately.

See [Codex models](https://learn.chatgpt.com/docs/models) and
[Gemini thinking levels](https://ai.google.dev/gemini-api/docs/thinking).

## Anthropic

| Model | Assignment | Starting effort |
| --- | --- | --- |
| Haiku 5.5 (`claude-haiku-5-5`) | Simple extraction, short tasks | `medium` |
| Sonnet 5.5 (`claude-sonnet-5-5`) | Investigation, synthesis, focused review | `high` |
| Opus 5.5 (`claude-opus-5-5`) | Hard diagnosis, hypothesis checks, adversarial review | `medium` |
| Fable 5.2 (`claude-fable-5-2`) | Complex read-only research or domain reasoning | `high` |

On long prompts, Haiku `low` risks skipped checks. Try Sonnet `medium` for well-specified steps or Opus `high`
where verification shows a gain. For Fable, try `medium` or `low` if quality holds; justify and budget `xhigh` or
`max`. Diagnose evidence, scope and capability before raising effort after a failure.

See [model roles](https://code.claude.com/docs/en/model-config),
[IDs](https://platform.claude.com/docs/en/about-claude/models/overview),
[effort](https://platform.claude.com/docs/en/build-with-claude/effort) and
[Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview).

## Resolve And Refresh

- Confirm deployment aliases where possible. Leave unresolved identities unknown in measurements. Don't infer
  capability or price from names, silently substitute a newer model or transfer results across versions.
- Distinguish effort, thinking budget, speed and context. Omit unsupported optional controls. Don't carry effort
  settings across versions or treat defaults as spending caps. Check primary docs for material gaps or changes in
  model, alias, provider, host or policy.
- Keep working profiles in consideration, including inexpensive models at higher effort. Use [tuning.md](tuning.md)
  when changing hints. Model changes don't activate statistics collection.
