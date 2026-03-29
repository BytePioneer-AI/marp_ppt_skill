---
name: marp-agent-main
description: "Use this skill when the user wants to generate a Marp presentation, PPT, slides, or deck. It applies when the full generation workflow should start from inputs such as topic, audience, style, or similar briefing details."
---

# Marp Agent Main

Use this skill as the workflow entrypoint for the repo.

## Goal

Turn a short user brief into a ready-to-run deck generation task, then route it through theme selection, outline generation, and content generation. This skill does not finish the deck by itself. The final user-facing deliverable of the full workflow is `deck.pptx`. Downstream `deck.md` is an intermediate artifact, not the final delivery.

## Required inputs

- User request
- Target audience if available
- Tone or style preference if available

## Read first

- `configs/page_rules.yaml`
- `configs/themes.yaml`
- `configs/generation_rules.yaml`

## Workflow

### Stage 1. Parse the brief

- Extract or infer:
  - `topic`
  - `audience`
  - `tone`
  - `constraints`
  - `keywords`
- Write or update `brief.json`.
- Keep the brief concise and structured.

### Stage 2. Recommend themes

- Score themes from `configs/themes.yaml` against the topic, audience, and tone.
- Recommend exactly 3 themes.
- Give each theme a one-line rationale.
- Make the visual differences explicit, not just the palette differences.
- For each candidate, surface its `design_direction`, `signature_motif`, and font pairing in plain language.
- Do not present three near-identical safe corporate themes.
- Write or update `theme-options.md`.

### Stage 3. Prepare research log

- Create or update `research_notes.md`.
- Always use Codex built-in web search at least once before handing off downstream.
- Use the first search to strengthen one of these areas:
  - problem framing for the background page
  - module or process decomposition for the solution or flow page
  - credible wording for the value page
- Record every search using this minimum structure:
  - `Query: ...`
  - `Adopted: ...`
  - `Ignored: ...`
- Do not leave placeholder text in `research_notes.md`.

### Stage 4. Resolve theme selection

- Always stop after writing `brief.json`, `theme-options.md`, and `research_notes.md`.
- Ask the user to choose one theme before continuing.
- Do not auto-pick a theme, even if one option looks like the best match.
- Persist the selection through `python workflow/run_agent.py select-theme --run <run-dir> --theme <theme-id>` so the choice is written into `brief.json` and recorded in the trace.
- Do not invoke downstream generation until `selected_theme` is set in `brief.json`.

### Stage 5. Hand off downstream

- After the user selects a theme, ensure the chosen theme is written into `brief.json`.
- Then invoke `marp-outline` to write and validate `outline.json`.
- Then invoke `marp-content` to write `slides.json`, `deck.md`, validate both files, and export the final `deck.pptx`.
- Do not treat `deck.md` as final completion. The workflow is only fully delivered after downstream export succeeds.

## Design framing

- Treat theme selection as choosing a visual system, not just a color palette.
- Use `configs/themes.yaml` to preserve a distinct aesthetic point of view for the chosen theme.
- Favor themes with a memorable cover motif, strong hierarchy, and a clear content personality.
- Avoid generic AI deck aesthetics such as bland system-font business slides, evenly weighted layouts, and slides that have no focal point.

## Trace logging

- Treat `trace.jsonl` as the source of truth for workflow history and `trace.html` as its rendered view.
- Prefer `python workflow/run_agent.py mark --run <run-dir> --event <event-id>` for standard trace events.
- Reserve `python scripts/trace_event.py ...` for low-level debugging or non-standard events that are not covered by the predefined event list.
- Prefer deterministic commands for user-facing transitions, especially theme selection.

## Output contract

Leave the run directory in one of these valid states:

- Waiting for theme selection:
  - `brief.json`
  - `theme-options.md`
  - `research_notes.md`
- Ready for downstream generation:
  - the user has explicitly chosen a theme
  - `selected_theme` is set in `brief.json`
  - downstream skills can continue without re-parsing the request

This skill must not claim the PPT is finished. `deck.pptx` is produced later by downstream execution.

## Failure handling

- If required inputs are missing or too ambiguous to form a usable brief, stop and ask the user for clarification.
- If theme recommendation artifacts cannot be written, stop instead of proceeding to downstream skills.
- If theme selection has not been explicitly confirmed by the user, do not continue.
- If downstream generation later fails, do not reinterpret this skill as complete deck delivery.

## Guardrails

- Treat this skill as workflow orchestration, not slide writing
- Do not write full slide content here
- Do not skip theme recommendation
- Do not auto-select a theme
- Keep the deck fixed at 6 slides through downstream skills
- Do not invent citations or exact metrics without searching
- Do not claim that `deck.md` or `slides.json` is the final deliverable
- Do not promise Tailwind or web-only styling capabilities unless the repo explicitly adds that implementation path
