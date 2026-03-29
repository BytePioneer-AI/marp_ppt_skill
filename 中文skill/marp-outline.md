---
name: marp-outline-zh
description: "当演示文稿简报已经存在，并且你需要生成整份文稿的大纲时使用此技能。"
---

# Marp 大纲

只生成大纲。不要在这里编写完整的演示文稿 markdown。

## 首先读取

- `brief.json`
- `research_notes.md`
- `configs/themes.yaml`
- `configs/page_rules.yaml`
- `configs/generation_rules.yaml`

## 必需的页面顺序

1. `cover`
2. `background`
3. `solution`
4. `flow`
5. `value`
6. `summary`

## 工作流

1. 读取 `brief.json`，并在生成任何内容前确认其中存在 `selected_theme`。
2. 读取 `research_notes.md`，当 `search_mode` 为 `required` 时，确认它已包含至少一条真实搜索记录。若没有，必须先执行网页搜索再生成大纲。
3. 按要求的 6 页顺序写入 `outline.json`。
4. 运行 `python scripts/validate_outline.py <outline.json>`。
5. 只有在校验通过后，才记录完成并交接给 `marp-content`。

## 设计对齐

- 结合 `brief.json` 中的已选主题和 `configs/themes.yaml`，决定布局选择和写作提示。
- `outline.json` 中的 `layout` 和 `notes` 应体现所选主题的 `design_direction`、`signature_motif` 和 `layout_principles`。
- 让 6 页在视觉上保持变化，但风格上仍然统一。不要让所有页面退化成同一种通用卡片网格。

## 搜索要求

- 如果 `brief.json` 中有 `search_mode: required`，则在生成大纲前，除非 `research_notes.md` 已含有效搜索记录，否则必须至少执行一次 Codex 内置网页搜索。
- 保持搜索聚焦，不要把大纲生成变成研究报告。
- 每次搜索都要在 `research_notes.md` 中按以下格式记录：
  - `Query: ...`
  - `Adopted: ...`
  - `Ignored: ...`

## 输出格式

按以下结构写入 `outline.json`：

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

## 约束

- 恰好 6 页
- 标题必须简洁
- 页面类型顺序必须与要求顺序一致
- `notes` 应提供写作指引，而不是直接变成页面正文
- `notes` 必须带有足够的视觉意图，使 `marp-content` 能保留所选主题的个性
- 在此技能中不要写 `slides.json`、`deck.md` 或 `deck.pptx`

## 输出约定

只有在以下条件全部满足时，此技能才算完成：

- `outline.json` 已存在
- `outline.json` 已通过 `python scripts/validate_outline.py <outline.json>`
- `brief.json` 中存在 `selected_theme`
- 当前 run 已准备好交给 `marp-content`

## 交接

`outline.json` 写入并校验通过后，停止此技能并交接给 `marp-content`。不要在这里生成 deck 文本。

## 失败处理

- 在写 `outline.json` 前，先追加 started 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-started`
- 如果缺少 `selected_theme`，停止并要求先完成主题选择，不要自行推断
- 如果缺少必需搜索记录，则至少执行并记录一次搜索后再继续
- 如果 `outline.json` 无法生成或校验失败，追加：
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-failed`
- 如果校验失败，不要继续到 `marp-content`
- 只写出了但校验失败的 `outline.json` 仍视为无效，必须重新生成并重新校验

## Trace 日志

- 在写 `outline.json` 前，先追加 started 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-started`
- 在 `outline.json` 写入且校验通过后，追加 completed 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-completed`
- 如果生成或校验失败，在停止前追加 failed 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-failed`

## 护栏

- 这里只生成大纲
- 不要在这里写 slide blocks 或完整 Marp markdown
- 不要跳过校验
- 没有 `selected_theme` 时不得继续
- 大纲失败后不得继续到 `marp-content`
