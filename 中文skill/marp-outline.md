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

1. 先读取 `brief.json`，确认其中已经存在 `selected_theme`，再开始生成。
2. 读取 `research_notes.md`，如果 `search_mode` 为 `required` 且还没有真实搜索记录，必须先执行网页搜索再生成大纲。
3. 按固定的 6 页顺序写入 `outline.json`。
4. 运行 `python scripts/validate_outline.py <outline.json>`。
5. 只有在校验通过后，才记录完成并交接给 `marp-content`。

## 设计对齐

- 结合 `brief.json` 中的已选主题和 `configs/themes.yaml`，决定每一页的大纲布局和写作提示。
- `outline.json` 里的 `layout` 和 `notes` 应体现所选主题的 `design_direction`、`signature_motif` 和 `layout_principles`。
- 6 页之间要有视觉变化，但整体风格必须一致，不要让所有页都退化成同一种通用卡片网格。

## 搜索要求

- 如果 `brief.json` 中的 `search_mode` 是 `required`，则在大纲生成前必须至少完成一次 Codex 内置网页搜索，除非 `research_notes.md` 已经包含有效搜索记录。
- 保持搜索聚焦，不要把大纲生成变成研究报告。
- 每次搜索都要按以下格式记录到 `research_notes.md`：
  - `Query: ...`
  - `Adopted: ...`
  - `Ignored: ...`

## 输出格式

写入 `outline.json`，结构如下：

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

- 必须恰好 6 页
- 标题必须简洁
- 页面类型顺序必须与要求一致
- `notes` 用于指导写作，不应直接成为页面正文
- `notes` 还应包含足够的视觉意图，便于 `marp-content` 保持主题气质
- 不要在这个技能中写入 `slides.json`、`deck.md` 或 `deck.pptx`

## 输出约定

只有在满足以下全部条件时，这个技能才算完成：

- `outline.json` 已生成
- `outline.json` 已通过 `python scripts/validate_outline.py <outline.json>` 校验
- `brief.json` 中已经存在 `selected_theme`
- 当前运行目录已准备好交给 `marp-content`

## 交接

在 `outline.json` 写完并校验通过后，停止本技能并交给 `marp-content`。不要在这里生成 deck 正文。

## 失败处理

- 在写入 `outline.json` 之前，先写一条 started 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-started`
- 如果 `selected_theme` 缺失，就停止并要求先完成主题选择，而不是自行推断。
- 如果缺少必需的搜索记录，先补搜索并记录，再继续。
- 如果 `outline.json` 无法生成，或校验失败，写入：
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-failed`
- 如果校验失败，不要继续进入 `marp-content`。
- 已写出但未通过校验的 `outline.json` 视为无效，必须重新生成并重新校验。

## 链路追踪

- 在写入 `outline.json` 之前，先写一条 started 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-started`
- 在 `outline.json` 写完且校验通过后，写一条 completed 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-completed`
- 如果生成或校验失败，在停止前写一条 failed 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event outline-failed`

## 约束补充

- 这里只生成大纲
- 不要在这里写页面 blocks 或完整 Marp markdown
- 不要跳过校验
- 没有 `selected_theme` 时不要继续
- 任何大纲失败后都不要继续进入 `marp-content`
