---
name: marp-agent-main
description: Use this skill when the user wants a 6-page Marp presentation generated from a short brief, especially when the workflow should first recommend a few style themes, then produce an outline, structured slide content, and final Marp markdown.
---

# Marp Agent Main

Run this skill as the entrypoint for the repo.

## Required inputs

- User request
- Target audience if available
- Tone or style preference if available

## Files to read first

- `configs/page_rules.yaml`
- `configs/themes.yaml`
- `configs/generation_rules.yaml`

## Workflow

1. Parse the request into a brief with:
   - `topic`
   - `audience`
   - `tone`
   - `constraints`
   - `keywords`
2. Recommend exactly 3 themes from `configs/themes.yaml`.
3. Ask the user to choose one theme unless the request explicitly says to auto-pick.
4. Write or update:
   - `brief.json`
   - `theme-options.md`
   - `research_notes.md`
5. After theme selection, continue with:
   - `marp-outline`
   - `marp-content`

## Search policy

Do not search by default for every request.

Use Codex built-in web search only when:

- the topic contains unfamiliar proper nouns or domain terms
- the background page needs factual support
- the value page would benefit from concrete examples or stronger wording

When you search, record:

- query used
- useful findings
- which findings were ignored

Save that to `research_notes.md`.

## Output contract

This skill should leave the run directory in a state where the next skill can continue cleanly.

- `brief.json` must be structured and concise
- `theme-options.md` must present 3 candidate themes with one-line rationale each
- `research_notes.md` must exist even if no search was needed

## Guardrails

- Keep the deck fixed at 6 slides
- Do not start writing full slide content here
- Do not skip theme recommendation
- Do not invent citations or exact metrics without searching

