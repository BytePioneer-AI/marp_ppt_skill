---
name: marp-agent-main-zh
description: "当用户希望生成 Marp 演示文稿、PPT、slides 或 deck 时使用此技能。适用于从主题、受众、风格等信息启动整套生成流程的场景。"
---

# Marp 主代理

将此技能作为该仓库的工作流入口运行。

## 目标

把一段简短用户需求转换为一个可继续执行的演示文稿生成任务，并将其路由到主题选择、大纲生成和内容生成阶段。这个技能本身不会完成整份演示文稿的交付。整条工作流面向用户的最终交付物是 `deck.pptx`。下游产生的 `deck.md` 只是中间产物，不代表最终交付完成。

## 必需输入

- 用户请求
- 目标受众（如果有）
- 语气或风格偏好（如果有）

## 首先读取

- `configs/page_rules.yaml`
- `configs/themes.yaml`
- `configs/generation_rules.yaml`

## 工作流

### 阶段 1：解析简报

- 提取或推断：
  - `topic`
  - `audience`
  - `tone`
  - `constraints`
  - `keywords`
- 写入或更新 `brief.json`
- 保持简报结构化且简洁

### 阶段 2：推荐主题

- 根据主题、受众和风格，从 `configs/themes.yaml` 中对主题进行匹配
- 恰好推荐 3 个主题
- 为每个主题给出一句理由
- 不要只区分颜色，还要明确区分视觉方向
- 对每个候选主题，都要用易懂语言说明它的 `design_direction`、`signature_motif` 和字体组合
- 不要给出 3 个几乎一样的安全型商务主题
- 写入或更新 `theme-options.md`

### 阶段 3：准备研究记录

- 创建或更新 `research_notes.md`
- 在进入下游阶段前，始终至少执行一次 Codex 内置网页搜索
- 优先用第一次搜索补强以下任一方面：
  - 背景页的问题定义
  - 方案页或流程页的模块、步骤拆解
  - 价值页的可信表达
- 每次搜索至少按以下格式记录：
  - `Query: ...`
  - `Adopted: ...`
  - `Ignored: ...`
- 不要在 `research_notes.md` 中保留占位文本

### 阶段 4：确定主题

- 在写完 `brief.json`、`theme-options.md` 和 `research_notes.md` 后，始终先停止
- 必须先让用户选择一个主题，再继续后续阶段
- 即使某个主题看起来最匹配，也不要自动代用户选择
- 通过 `python workflow/run_agent.py select-theme --run <run-dir> --theme <theme-id>` 持久化用户选择，这样既会写回 `brief.json`，也会写入链路追踪记录
- 在 `brief.json` 的 `selected_theme` 设置完成前，不要启动下游生成

### 阶段 5：向下游交接

- 用户选择主题后，先确保选中的主题已经写回 `brief.json`
- 然后调用 `marp-outline` 生成并校验 `outline.json`
- 再调用 `marp-content` 生成 `slides.json`、`deck.md`，完成校验，并导出最终的 `deck.pptx`
- 不要把 `deck.md` 视为任务完成。只有下游导出成功后，整条工作流才算真正交付完成。

## 设计取向

- 把主题选择视为选择一套完整视觉系统，而不只是换一个色板。
- 使用 `configs/themes.yaml` 中的视觉字段，保持每个主题有明确的审美立场。
- 优先选择有记忆点的封面母题、清晰层次和明确内容气质的主题表达。
- 避免生成那种“标准商务模板感”的 AI 审美，例如系统字体、平均用力的布局和没有视觉焦点的页面。

## 链路追踪

- 把 `trace.jsonl` 视为链路历史的事实来源，把 `trace.html` 视为渲染结果。
- 标准链路事件优先通过 `python workflow/run_agent.py mark --run <run-dir> --event <event-id>` 记录。
- 只有在预定义事件不够用、需要底层调试或临时扩展时，才直接使用 `python scripts/trace_event.py ...`。
- 对主题选择这类用户动作，优先使用确定性脚本，而不是只在文本里说明。

## 输出约定

让运行目录保持在以下两种有效状态之一：

- 等待主题选择：
  - `brief.json`
  - `theme-options.md`
  - `research_notes.md`
- 可继续向下游生成：
  - 用户已经明确选择主题
  - `brief.json` 中已经设置 `selected_theme`
  - 下游技能无需重新解析请求即可继续执行

这个技能不得宣称 PPT 已完成。`deck.pptx` 由下游阶段生成。

## 失败处理

- 如果必需输入缺失，或请求过于模糊而无法形成可用简报，就停止并向用户澄清。
- 如果主题推荐相关产物无法写入，不要继续进入下游技能。
- 如果用户没有明确确认主题选择，不要继续。
- 如果下游阶段之后失败，也不要把这个技能误判为已经完成整份 PPT 交付。

## 约束

- 把这个技能视为工作流编排器，而不是页面内容生成器
- 不要在这里编写完整的页面内容
- 不要跳过主题推荐
- 不要自动选择主题
- 通过下游技能保持演示文稿固定为 6 页
- 未经搜索，不要编造引用或精确指标
- 不要把 `deck.md` 或 `slides.json` 声称为最终交付物
- 只有在仓库真的加入对应实现链路时，才可以承诺 Tailwind 或其他 Web-only 样式能力
