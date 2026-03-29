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

1. 先确认 `outline.json` 已经存在，并且它是当前被批准的大纲输入。
2. 将大纲中的每一页扩展为结构化页面内容。
3. 如果 `search_mode` 为 `required` 且 `research_notes.md` 还没有真实搜索记录，必须先执行网页搜索再写内容。
4. 写入 `slides.json`。
5. 写入最终的 `deck.md`。
6. 运行 `python scripts/validate_slides.py <slides.json>`。
7. 运行 `python scripts/validate_marp.py <deck.md>`。
8. 只有在两个校验都通过后，才能通过 `python workflow/run_agent.py export --run <run-dir>` 导出最终 PPTX。
9. 在 `deck.pptx` 成功生成前，不得宣告任务完成。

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
- 编写 `deck.md` 时，要保证它可直接用于 `python workflow/run_agent.py export --run <run-dir>`

## 设计系统规则

- 把选中主题视为完整视觉系统，而不只是配色：必须读取并体现 `palette`、`font`、`design_direction`、`signature_motif`、`layout_principles`、`avoid`。
- 整份 6 页文稿必须保持一个清晰且一致的审美方向，不要混搭互不相干的风格。
- 优先把样式集中写在 Marp frontmatter 的 `style: |` 中，并建立语义类名，例如 `.hero`、`.section-grid`、`.timeline`、`.callout`、`.metric-card`。
- 重点通过标题层次、文字密度、留白、分组、背景和边界建立质感，而不是堆叠装饰。
- 不同页型必须有不同构图：
  - 封面：有记忆点标题、受众提示和一个清晰主视觉母题
  - 背景页：通过对比、张力或问题卡片建立问题框架
  - 方案页：体现结构分组、能力栈或模块图式
  - 流程页：有明显顺序感和方向感
  - 价值页：用收益卡片、前后对比或结果分组来表达价值
  - 总结页：用简洁清单加收束型 callout 完成落点
- 优先使用能稳定导出到 PPT 的背景、边框、渐变和分组方式。
- 避免“AI 默认审美”：普通蓝白模板、系统字体、平均用力的卡片堆砌、没有视觉焦点的页面。
- 不要依赖 hover、scroll 触发、交互动效，也不要默认 Tailwind utility class 可直接生效，除非仓库真的加入了 Tailwind 构建链。

## 搜索策略

- 如果 `brief.json` 中的 `search_mode` 是 `required`，则在内容生成前必须至少完成一次 Codex 内置网页搜索。
- 搜索优先用于以下页面增强：
  - 为背景页补充定义或框架说明
  - 为流程页提供更好的过程拆解
  - 为价值页提供更有力的收益表述
- 将搜索洞见按以下格式记录到 `research_notes.md`：
  - `Query: ...`
  - `Adopted: ...`
  - `Ignored: ...`

## 导出策略

- `deck.md` 不是最终交付物。
- 两个校验都通过后，必须导出 `deck.pptx`。
- 标准导出命令：
  - `python workflow/run_agent.py export --run <run-dir>`
- 当用户明确要求可编辑版时，使用：
  - `python workflow/run_agent.py export --run <run-dir> --editable`
- 不要跳过导出。
- 如果只有 `slides.json` 和 `deck.md`，不得宣称已经完成。

## 输出约定

只有在满足以下全部条件时，这个技能才算完成：

- `slides.json` 已生成，并通过 `python scripts/validate_slides.py <slides.json>` 校验
- `deck.md` 已生成，并通过 `python scripts/validate_marp.py <deck.md>` 校验
- `deck.pptx` 已从 `deck.md` 成功导出
- 用户无需额外手动导出，就可以直接使用 PPT

## 失败处理

- 在开始扩写内容前，先写一条 started 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event content-started`
- 如果 `outline.json` 缺失或不可用，就停止，不要生成部分下游产物。
- 如果缺少必需的搜索记录，先补搜索并记录，再继续。
- 如果 `slides.json` 生成失败，写入：
  - `python workflow/run_agent.py mark --run <run-dir> --event content-failed`
  然后停止。
- 如果 `deck.md` 生成失败，同样写入 failed 事件并停止。
- 如果任一校验失败，写入 failed 事件并停止。不要导出。
- 如果 PPTX 导出失败，也视为整个技能失败，写入 failed 事件并停止。
- 只有 `deck.md` 但没有成功导出 `deck.pptx`，不算完成结果。

## 链路追踪

- 在开始扩写内容前，先写一条 started 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event content-started`
- 只有在 `slides.json`、`deck.md`、`deck.pptx` 都成功产出，且必需校验全部通过后，才写一条 completed 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event content-completed`
- 如果生成、校验或导出失败，在停止前写一条 failed 事件：
  - `python workflow/run_agent.py mark --run <run-dir> --event content-failed`

## 约束

- 不要在这里重新生成大纲
- 不要修改页数或页面顺序
- 不要跳过任一校验
- 在两个校验通过前，不要导出
- 不要把 `deck.md` 声称为最终交付物
- 在 `deck.pptx` 存在前，不要宣告完成
