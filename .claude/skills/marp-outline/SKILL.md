---
name: marp-outline
description: "Use this skill when a presentation brief already exists and you need to generate the deck outline."
---

# Marp Outline

Generate the outline only. Do not write the full deck markdown here.

## Read first

- `brief.json`
- `research_notes.md`
- `configs/page_rules.yaml`
- `configs/generation_rules.yaml`

## Required slide order

1. `cover`
2. `background`
3. `solution`
4. `flow`
5. `value`
6. `summary`

## Workflow

1. Read `brief.json` and confirm `selected_theme` is present before generating anything.
2. Read `research_notes.md` and only use search when the existing context is not enough.
3. Write `outline.json` in the required 6-slide order.
4. Run `python scripts/validate_outline.py <outline.json>`.
5. Only after validation passes, record completion and hand off to `marp-content`.

## When to search

Use Codex built-in web search only if:

- the topic includes a specific product, framework, or emerging concept
- the background page needs a sharper problem framing
- the value page needs a more credible benefit statement

Keep the search targeted. Do not turn outline generation into a research report. If you search, record the query, adopted findings, and ignored findings in `research_notes.md`.

## Output format

Write `outline.json` with this shape:

```json
{
  "topic": "string",
  "audience": "string",
  "tone": "string",
  "selected_theme": "theme-id",
  "slides": [
    {
      "index": 1,
      "type": "cover",
      "title": "short title",
      "objective": "what this page must achieve",
      "layout": "preferred layout from config",
      "notes": "1-2 sentence writing guidance"
    }
  ]
}
```

## Constraints

- Exactly 6 slides
- Title must be concise
- Page type order must match the required order
- Notes should guide writing, not become page text
- Do not write `slides.json`, `deck.md`, or `deck.pptx` in this skill

## Output contract

This skill is only complete when all of the following are true:

- `outline.json` exists
- `outline.json` passed `python scripts/validate_outline.py <outline.json>`
- `selected_theme` is present in `brief.json`
- the run is ready for `marp-content`

## Handoff

After `outline.json` is written and validated, stop this skill and hand off to `marp-content`. Do not generate deck text here.

## Failure handling

- Before writing `outline.json`, append a started event:
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-started`
- If `selected_theme` is missing, stop and ask for theme selection instead of inferring one.
- If `outline.json` cannot be generated or validation fails, append:
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-failed`
- If validation fails, do not continue to `marp-content`.
- Treat a written but failed `outline.json` as invalid until regenerated and revalidated.

## Trace logging

- Before writing `outline.json`, append a started event:
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-started`
- After `outline.json` is written and validation passes, append a completed event:
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-completed`
- If generation or validation fails, append a failed event before stopping:
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-failed`

## Guardrails

- Generate the outline only
- Do not write slide blocks or full Marp markdown here
- Do not skip validation
- Do not proceed without `selected_theme`
- Do not continue to `marp-content` after any outline failure
