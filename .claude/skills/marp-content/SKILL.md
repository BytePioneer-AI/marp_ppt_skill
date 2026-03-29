---
name: marp-content
description: "Use this skill when an approved outline already exists and you need to turn it into structured slide content, the final deck markdown, and the exported PPTX."
---

# Marp Content

This skill writes structured slide content, the final deck markdown, and the exported PPTX. `deck.md` is an intermediate artifact. `deck.pptx` is the final user-facing deliverable.

## Read first

- `brief.json`
- `outline.json`
- `research_notes.md`
- `configs/page_rules.yaml`
- `configs/themes.yaml`
- `configs/generation_rules.yaml`

## Responsibilities

1. Confirm `outline.json` already exists and is the approved input.
2. Expand each outline page into structured slide content.
3. Confirm `research_notes.md` already contains at least one real search log when `search_mode` is `required`. If not, perform web search before writing content.
4. Write `slides.json`.
5. Write final `deck.md`.
6. Run `python scripts/validate_slides.py <slides.json>`.
7. Run `python scripts/validate_marp.py <deck.md>`.
8. Only if both validations pass, export the final PPTX with `python workflow/run_agent.py export --run <run-dir>`.
9. Do not declare completion until `deck.pptx` exists and export succeeded.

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
- Author `deck.md` so it is ready for `python workflow/run_agent.py export --run <run-dir>`

## Design system rules

- Read the selected theme as a full visual system: `palette`, `font`, `design_direction`, `signature_motif`, `layout_principles`, and `avoid`.
- Commit to one clear aesthetic direction across all 6 slides. Do not mix multiple unrelated visual styles in one deck.
- Use Marp frontmatter `style: |` as the primary style source and create semantic classes such as `.hero`, `.section-grid`, `.timeline`, `.callout`, or `.metric-card`.
- Make typography intentional. Strong title hierarchy, controlled body density, and consistent spacing matter more than decorative clutter.
- Give each page type a distinct composition:
  - cover: a memorable headline, a clear audience cue, and one signature visual motif
  - background: problem framing through comparison, tension, or clustered pain-point cards
  - solution: architectural grouping, capability stack, or module map
  - flow: directional process layout with obvious sequence
  - value: benefit cards, before-after framing, or outcome grouping
  - summary: concise checklist plus a strong closing callout
- Prefer backgrounds, borders, gradients, and grouping devices that survive PPT export.
- Avoid generic AI aesthetics: default blue-white templates, system-font blandness, equal-weight filler cards, and slides with no focal point.
- Do not rely on hover states, scroll-triggered motion, or Tailwind utility classes unless the repo explicitly adds a Tailwind build step.

## Search policy

- If `brief.json` has `search_mode: required`, at least one Codex built-in web search must be completed and recorded before content generation.
- Use search to improve one or more of these pages materially:
  - definition or framing for the background page
  - a stronger process decomposition for the flow page
  - more credible benefit wording for the value page
- Record search-derived insights in `research_notes.md` using:
  - `Query: ...`
  - `Adopted: ...`
  - `Ignored: ...`

## Export policy

- `deck.md` is not the final deliverable.
- After both validators pass, you must export `deck.pptx`.
- Standard export command:
  - `python workflow/run_agent.py export --run <run-dir>`
- Editable export command when explicitly requested:
  - `python workflow/run_agent.py export --run <run-dir> --editable`
- Do not skip export.
- Do not claim success if only `slides.json` and `deck.md` exist.

## Output contract

This skill is only complete when all of the following are true:

- `slides.json` exists and passed `python scripts/validate_slides.py <slides.json>`
- `deck.md` exists and passed `python scripts/validate_marp.py <deck.md>`
- `deck.pptx` was successfully exported from `deck.md`
- the user can consume the PPT without additional manual export work

## Failure handling

- Before expanding the outline, append a started event:
  - `python workflow/run_agent.py mark --run <run-dir> --event content-started`
- If `outline.json` is missing or unusable, stop and do not generate partial downstream outputs.
- If required search notes are missing, perform and record search before generating downstream outputs.
- If `slides.json` generation fails, append:
  - `python workflow/run_agent.py mark --run <run-dir> --event content-failed`
  and stop.
- If `deck.md` generation fails, append the same failed event and stop.
- If either validator fails, append the same failed event and stop. Do not export.
- If PPTX export fails, treat the skill as failed, append the same failed event, and stop.
- A written `deck.md` without a successful `deck.pptx` export is not a completed result.

## Trace logging

- Before expanding the outline, append a started event:
  - `python workflow/run_agent.py mark --run <run-dir> --event content-started`
- After `slides.json`, `deck.md`, and `deck.pptx` are all successfully produced and required validations pass, append a completed event:
  - `python workflow/run_agent.py mark --run <run-dir> --event content-completed`
- If generation, validation, or export fails, append a failed event before stopping:
  - `python workflow/run_agent.py mark --run <run-dir> --event content-failed`

## Guardrails

- Do not re-outline the deck here
- Do not change the slide count or page order
- Do not skip either validator
- Do not export before both validators pass
- Do not claim `deck.md` is the final deliverable
- Do not declare completion until `deck.pptx` exists
