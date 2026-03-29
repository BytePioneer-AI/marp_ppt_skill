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

- 根据主题、受众和风格，从 `configs/themes.yaml` 中对主题进行评分
- 恰好推荐 3 个主题
- 为每个主题给出一句理由
- 明确说明视觉差异，而不只是配色差异
- 对每个候选主题，都要用易懂语言说明它的 `design_direction`、`signature_motif` 和字体组合
- 不要给出 3 个几乎一样的安全型商务主题
- 写入或更新 `theme-options.md`

### 阶段 3：准备研究记录

- 创建或更新 `research_notes.md`
- 在交接到下游前，始终至少执行一次 Codex 内置网页搜索
- 用第一次搜索补强以下任一方面：
  - 背景页的问题定义
  - 方案页或流程页的模块、步骤拆解
  - 价值页的可信表达
- 每次搜索至少按以下格式记录：
  - `Query: ...`
  - `Adopted: ...`
  - `Ignored: ...`
- 不要在 `research_notes.md` 中留下占位文本

### 阶段 4：确定主题选择

- 在写完 `brief.json`、`theme-options.md` 和 `research_notes.md` 后，必须暂停
- 让用户先选定一个主题，再继续
- 即使某个主题看起来最合适，也不要自动代选
- 通过 `python workflow/run_agent.py select-theme --run <run-dir> --theme <theme-id>` 持久化用户选择，使选择写入 `brief.json` 并记录进 trace
- 在 `brief.json` 中的 `selected_theme` 被设置前，不得启动下游生成

### 阶段 5：交接下游

- 用户选定主题后，确认所选主题已经写入 `brief.json`
- 然后调用 `marp-outline` 生成并校验 `outline.json`
- 再调用 `marp-content` 生成 `slides.json`、`deck.md`，校验两者，并导出最终 `deck.pptx`
- 不要把 `deck.md` 当作最终完成标志。只有下游导出成功，工作流才算真正交付完成

## 设计框架

- 把主题选择视为选择一套视觉系统，而不仅仅是颜色方案
- 用 `configs/themes.yaml` 保持所选主题鲜明且独特的审美方向
- 优先选择具有可记忆封面母题、清晰层级和明确内容个性的主题
- 避免通用 AI 演示稿审美，例如平庸的系统字体商务页、均匀乏味的布局、没有视觉焦点的页面

## Trace 日志

- 将 `trace.jsonl` 视为工作流历史的事实来源，将 `trace.html` 视为其渲染视图
- 对标准 trace 事件，优先使用 `python workflow/run_agent.py mark --run <run-dir> --event <event-id>`
- 只有在底层调试或预定义事件列表未覆盖的非标准事件场景下，才使用 `python scripts/trace_event.py ...`
- 对用户可感知的状态切换，尤其是主题选择，优先采用确定性的命令写入

## 输出约定

让运行目录停留在以下任一有效状态：

- 等待主题选择：
  - `brief.json`
  - `theme-options.md`
  - `research_notes.md`
- 已准备好进入下游生成：
  - 用户已明确选择主题
  - `brief.json` 中已设置 `selected_theme`
  - 下游技能可以直接继续，而无需重新解析请求

此技能不得声称 PPT 已完成。`deck.pptx` 会在后续下游执行中生成。

## 失败处理

- 如果缺少必需输入，或信息含糊到无法形成可用简报，停止并向用户澄清
- 如果无法写出主题推荐相关产物，停止，不要继续下游技能
- 如果主题选择尚未得到用户明确确认，不得继续
- 如果后续下游生成失败，不要把本技能误判为已完成整份演示稿交付

## 护栏

- 把此技能视为工作流编排，而不是写页面内容
- 不要在这里写完整页面内容
- 不要跳过主题推荐
- 不要自动选择主题
- 下游技能中的页数固定为 6 页
- 未经搜索，不要捏造引用或精确指标
- 不要声称 `deck.md` 或 `slides.json` 是最终交付物
- 除非仓库明确加入该实现路径，否则不要承诺 Tailwind 或仅限 Web 的样式能力
