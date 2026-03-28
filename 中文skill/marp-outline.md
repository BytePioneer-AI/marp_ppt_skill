---
name: marp-outline-zh
description: "当演示文稿简报已经存在，并且你需要生成整份文稿的大纲时使用此技能。"
---

# Marp 大纲

只生成大纲。不要在这里编写完整的演示文稿 markdown。

## 首先读取

- `brief.json`
- `research_notes.md`
- `configs/page_rules.yaml`
- `configs/generation_rules.yaml`

## 必需的页面顺序

1. `cover`
2. `background`
3. `solution`
4. `flow`
5. `value`
6. `summary`

## 何时搜索

在以下情况下使用 Codex 内置网页搜索：

- 主题包含特定产品、框架或新兴概念
- 背景页需要更清晰的问题定义
- 价值页需要更可信的收益表述

保持搜索聚焦。不要把大纲生成变成一份研究报告。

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

## 交接

在 `outline.json` 完成后，运行 `python scripts/validate_outline.py <outline.json>`。
