---
name: marp-content-zh
description: "当已存在经确认的大纲，并且你需要将其扩展为结构化页面内容和最终演示文稿 markdown 时使用此技能。"
---

# Marp 内容

此技能既负责写结构化页面内容，也负责生成最终演示文稿。

## 首先读取

- `brief.json`
- `outline.json`
- `research_notes.md`
- `configs/page_rules.yaml`
- `configs/themes.yaml`
- `configs/generation_rules.yaml`

## 职责

1. 将大纲中的每一页扩展为结构化页面内容
2. 仅在特定页面需要事实支撑时使用搜索
3. 写入 `slides.json`
4. 写入最终的 `deck.md`

## `slides.json` 结构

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

## Markdown 规则

- 演示文稿固定为 6 页
- 包含有效的 Marp frontmatter
- 通过样式变量或 CSS 类体现主题
- 优先使用简短要点、卡片式布局和双栏布局，而不是密集段落
- 每一页都应通过布局或 HTML 结构体现出明确的视觉呈现方式

## 搜索策略

仅当搜索能显著提升页面质量时才搜索：

- 为背景页补充定义或框架说明
- 为流程页提供更好的过程拆解
- 为价值页提供更有力的收益表述

将任何来自搜索的洞见记录到 `research_notes.md`。

## 交接

写完文件后，运行：

- `python scripts/validate_slides.py <slides.json>`
- `python scripts/validate_marp.py <deck.md>`

只有在校验通过后，才应导出演示文稿。

## 链路追踪

- 在开始扩写内容前，先写一条 started 事件：
  - `python scripts/trace_event.py --run <run-dir> --actor skill --stage content --action generate-deck-content --status started --summary "Started structured slide and deck generation."`
- 在 `slides.json` 和 `deck.md` 写完且两个校验都通过后，写一条 completed 事件：
  - `python scripts/trace_event.py --run <run-dir> --actor skill --stage content --action generate-deck-content --status completed --summary "Wrote slides.json and deck.md and passed content validations." --file slides.json --file deck.md --meta skill=marp-content`
- 如果生成或校验失败，在停止前用相同的 action 写一条 `--status failed` 事件。
