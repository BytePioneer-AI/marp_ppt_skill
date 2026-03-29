---
name: marp-content-zh
description: "当已存在经确认的大纲，并且你需要将其扩展为结构化页面内容、最终演示文稿 markdown 以及导出的 PPTX 时使用此技能。"
---

# Marp 内容

此技能负责生成结构化页面内容、最终演示文稿 markdown，以及导出的 PPTX。`deck.md` 是中间产物，`deck.pptx` 才是面向用户的最终交付物。

## 首先读取

- `brief.json`
- `outline.json`
- `research_notes.md`
- `configs/page_rules.yaml`
- `configs/themes.yaml`
- `configs/generation_rules.yaml`

## 职责

1. 确认 `outline.json` 已经存在，并且它是当前被批准的大纲输入。
2. 将大纲中的每一页扩展为结构化页面内容。
3. 当 `search_mode` 为 `required` 时，确认 `research_notes.md` 已包含至少一条真实搜索记录。若没有，必须先执行网页搜索再写内容。
4. 写入 `slides.json`。
5. 写入最终的 `deck.md`。
6. 运行 `python scripts/validate_slides.py <slides.json>`。
7. 运行 `python scripts/validate_marp.py <deck.md>`。
8. 只有在两个校验都通过后，才能通过 `python workflow/run_agent.py export --run <run-dir>` 导出最终 PPTX。
9. 在 `deck.pptx` 存在且导出成功前，不得宣告任务完成。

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

- 整份 deck 固定为 6 页
- 包含合法的 Marp frontmatter
- 通过样式变量或 CSS 类让主题特征可见
- 优先使用简短 bullet、卡片和双栏布局，而不是密集段落
- 每一页都应通过布局或 HTML 结构暗示明确的视觉处理
- 编写 `deck.md` 时，要确保它可直接用于 `python workflow/run_agent.py export --run <run-dir>`

## 设计系统规则

- 将所选主题视为完整视觉系统：`palette`、`font`、`design_direction`、`signature_motif`、`layout_principles` 和 `avoid`
- 在全部 6 页中坚持一个清晰的审美方向，不要在同一份 deck 中混合多个无关视觉风格
- 以 Marp frontmatter 中的 `style: |` 作为主要样式来源，并创建语义化类名，如 `.hero`、`.section-grid`、`.timeline`、`.callout`、`.metric-card`
- 让排版有明确意图。强标题层级、受控正文密度和一致的间距，比装饰性杂糅更重要
- 让每种页面类型都有独特构图：
  - cover：有记忆点的标题、明确的受众提示和一个标志性视觉母题
  - background：通过对比、张力或聚合痛点卡片来建立问题框架
  - solution：用架构分组、能力栈或模块地图表达方案
  - flow：使用方向明确且顺序清晰的流程布局
  - value：使用收益卡片、前后对照或结果分组
  - summary：简洁清单加上强收束 callout
- 优先使用在 PPT 导出后仍能稳定保留的背景、边框、渐变和分组装置
- 避免泛化的 AI 审美：默认蓝白模板、平庸系统字体、同权重填充卡片、没有视觉焦点的页面
- 除非仓库明确加入 Tailwind 构建步骤，否则不要依赖悬停态、滚动触发动画或 Tailwind utility class

## 搜索策略

- 如果 `brief.json` 中有 `search_mode: required`，则在内容生成前必须至少完成一次 Codex 内置网页搜索并记录下来
- 使用搜索实质性增强以下一个或多个页面：
  - 背景页的定义或问题框架
  - 流程页更强的步骤拆解
  - 价值页更可信的收益表达
- 在 `research_notes.md` 中按以下格式记录搜索所得：
  - `Query: ...`
  - `Adopted: ...`
  - `Ignored: ...`

## 导出策略

- `deck.md` 不是最终交付物
- 两个校验都通过后，必须导出 `deck.pptx`
- 标准导出命令：
  - `python workflow/run_agent.py export --run <run-dir>`
- 明确要求可编辑导出时使用：
  - `python workflow/run_agent.py export --run <run-dir> --editable`
- 不得跳过导出
- 如果只有 `slides.json` 和 `deck.md`，不得宣称成功

## 输出约定

只有在以下条件全部满足时，此技能才算完成：

- `slides.json` 已存在，并通过 `python scripts/validate_slides.py <slides.json>`
- `deck.md` 已存在，并通过 `python scripts/validate_marp.py <deck.md>`
- `deck.pptx` 已从 `deck.md` 成功导出
- 用户无需额外手动导出就可以直接使用 PPT

## 失败处理

- 在展开大纲前，先追加 started 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event content-started`
- 如果 `outline.json` 缺失或不可用，停止，不要生成下游半成品
- 如果缺少必需搜索记录，先执行并记录搜索，再生成下游产物
- 如果 `slides.json` 生成失败，追加：
  - `python workflow/run_agent.py mark --run <run-dir> --event content-failed`
  然后停止
- 如果 `deck.md` 生成失败，追加同样的失败事件后停止
- 如果任一校验失败，追加同样的失败事件后停止。不得导出
- 如果 PPTX 导出失败，视为技能失败，追加同样的失败事件后停止
- 只写出了 `deck.md` 但没有成功导出 `deck.pptx`，不算完成结果

## Trace 日志

- 在展开大纲前，先追加 started 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event content-started`
- 当 `slides.json`、`deck.md` 和 `deck.pptx` 全部成功生成且所需校验通过后，追加 completed 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event content-completed`
- 如果生成、校验或导出失败，在停止前追加 failed 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event content-failed`

## 护栏

- 不要在这里重新生成大纲
- 不要更改页数或页面顺序
- 不要跳过任一校验
- 两个校验都通过前不得导出
- 不要声称 `deck.md` 是最终交付物
- 在 `deck.pptx` 存在前不得宣告完成
