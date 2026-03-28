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

## When to search

Use Codex built-in web search if:

- the topic includes a specific product, framework, or emerging concept
- the background page needs a sharper problem framing
- the value page needs a more credible benefit statement

Keep the search targeted. Do not turn outline generation into a research report.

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

## Handoff

After `outline.json` is complete, run `python scripts/validate_outline.py <outline.json>`.

## Trace logging

- Before writing `outline.json`, append a started event:
  - `python scripts/trace_event.py --run <run-dir> --actor skill --stage outline --action generate-outline --status started --summary "Started outline generation."`
- After `outline.json` is written and validation passes, append a completed event:
  - `python scripts/trace_event.py --run <run-dir> --actor skill --stage outline --action generate-outline --status completed --summary "Wrote outline.json and passed outline validation." --file outline.json --meta skill=marp-outline`
- If generation or validation fails, append the same action with `--status failed` before stopping.
