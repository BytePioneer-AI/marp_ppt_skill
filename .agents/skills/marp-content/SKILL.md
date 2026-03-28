---
name: marp-content
description: "Use this skill when an approved outline already exists and you need to turn it into structured slide content and the final deck markdown."
---

# Marp Content

This skill writes both structured slide content and the final deck.

## Read first

- `brief.json`
- `outline.json`
- `research_notes.md`
- `configs/page_rules.yaml`
- `configs/themes.yaml`
- `configs/generation_rules.yaml`

## Responsibilities

1. Expand each outline page into structured slide content
2. Use search only when a specific page needs factual support
3. Write `slides.json`
4. Write final `deck.md`

## `slides.json` shape

```json
{
  "topic": "string",
  "selected_theme": "theme-id",
  "slides": [
    {
      "index": 1,
      "type": "cover",
      "title": "string",
      "objective": "string",
      "layout": "string",
      "visual_hint": "string",
      "blocks": [
        {
          "kind": "subtitle",
          "text": "string"
        }
      ],
      "references": []
    }
  ]
}
```

## Markdown rules

- Keep the deck fixed at 6 slides
- Include valid Marp frontmatter
- Make the theme visible through style variables or CSS classes
- Prefer short bullets, cards, and two-column layouts over dense paragraphs
- Every slide should imply a visual treatment through layout or HTML structure

## Search policy

Search only when it improves the page materially:

- definition or framing for the background page
- a better process decomposition for the flow page
- stronger benefit wording for the value page

Record any search-derived insight in `research_notes.md`.

## Handoff

After writing the files, run:

- `python scripts/validate_slides.py <slides.json>`
- `python scripts/validate_marp.py <deck.md>`

Only after validation should you export the deck.

## Trace logging

- Before expanding the outline, append a started event:
  - `python scripts/trace_event.py --run <run-dir> --actor skill --stage content --action generate-deck-content --status started --summary "Started structured slide and deck generation."`
- After `slides.json` and `deck.md` are written and both validations pass, append a completed event:
  - `python scripts/trace_event.py --run <run-dir> --actor skill --stage content --action generate-deck-content --status completed --summary "Wrote slides.json and deck.md and passed content validations." --file slides.json --file deck.md --meta skill=marp-content`
- If generation or validation fails, append the same action with `--status failed` before stopping.
