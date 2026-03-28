# Marp PPT Agent

一个面向面试作业的精简实现：用 Codex repo-local skills 负责内容生成，用确定性脚本负责校验和导出。

项目目录和每个文件夹的含义见 [docs/project-overview.md](docs/project-overview.md)。

## 设计目标

- 固定输出 6 页 Marp PPT
- 先给用户 3 个主题样式候选，并等待用户选择后再继续
- 默认且必须使用 Codex 内置搜索，并把搜索轨迹写入 `research_notes.md`
- 把规则校验和导出收敛到脚本，避免把一切都塞进 prompt
- 用 `trace.jsonl` 和 `trace.html` 记录并展示一次 run 的上下游链路

## 架构

- `main skill`
  - 解析用户需求
  - 推荐 3 个主题样式并等待用户选择
  - 组织后续阶段的输出路径
- `outline skill`
  - 严格按固定 6 页生成大纲
  - 生成前至少完成一次搜索并沉淀研究记录
- `content skill`
  - 生成每页结构化内容和最终 `deck.md`
  - 用搜索结果补强背景、流程或价值表达
- `scripts`
  - `validate_research.py`
  - `validate_outline.py`
  - `validate_slides.py`
  - `validate_marp.py`
  - `export_marp.py`
  - `trace_event.py`（低层链路事件原语）
  - `render_trace.py`
- `workflow`
  - `run_agent.py` 负责初始化 run 目录、记录主题选择、统一 trace 打点、串联校验、导出和链路渲染

## 目录

```text
.
├── .agents/skills/
│   ├── marp-agent-main/
│   ├── marp-outline/
│   └── marp-content/
├── configs/
├── docs/
├── examples/
├── scripts/
└── workflow/
```

## 运行方式

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

Node.js 只用于导出 PPTX。导出脚本会通过 `npx @marp-team/marp-cli` 调用 Marp CLI。

### 2. 初始化一个 run

```bash
python workflow/run_agent.py init ^
  --slug ai-coding-agent ^
  --request "帮我做一份 6 页 PPT，主题是 AI Coding Agent 在研发团队中的落地价值" ^
  --audience "技术管理者" ^
  --tone "专业简洁"
```

这一步会创建：

- `runs/<slug>/brief.json`
- `runs/<slug>/theme-options.md`
- `runs/<slug>/research_notes.md`
- `runs/<slug>/trace.jsonl`
- `runs/<slug>/trace.html`

初始化后不会自动选择主题，且后续生成前必须先完成至少一次搜索并写入 `research_notes.md`，再继续生成 `outline.json`、`slides.json` 和 `deck.md`。

### 3. 记录用户主题选择

```bash
python workflow/run_agent.py select-theme ^
  --run runs/ai-coding-agent ^
  --theme executive-blueprint
```

这一步会：

- 把 `selected_theme` 写回 `brief.json`
- 追加一条主题选择事件到 `trace.jsonl`
- 自动刷新 `trace.html`

### 4. 在 Codex 中使用 repo-local skills

推荐顺序：

1. 使用 `marp-agent-main`，根据 `brief.json` 给出 3 个主题样式并确认最终主题
2. 使用 `marp-outline`，生成 `outline.json`
3. 使用 `marp-content`，生成 `slides.json` 和 `deck.md`

三个 skill 都会读取：

- `configs/page_rules.yaml`
- `configs/themes.yaml`
- `configs/generation_rules.yaml`

其中：

- `marp-outline` 和 `marp-content` 在关键阶段应通过 `python workflow/run_agent.py mark --event ...` 追加标准事件
- `python workflow/run_agent.py check` 会先校验 `research_notes.md` 是否满足强制搜索要求
- 每次追加事件后都会自动刷新 `trace.html`

### 5. 运行校验

```bash
python workflow/run_agent.py check --run runs/ai-coding-agent
```

### 6. 导出 PPTX

```bash
python workflow/run_agent.py export --run runs/ai-coding-agent
```

导出产物默认写入：

- `runs/<slug>/deck.pptx`

### 7. 手动重建链路页面

```bash
python workflow/run_agent.py render-trace --run runs/ai-coding-agent
```

默认情况下，`trace.html` 会在每次 trace 事件写入后自动刷新；这个命令用于模板调整后的重建。

## 示例结果

仓库内置了 2 组示例，便于直接演示：

- `examples/ai-coding-agent/`
- `examples/knowledge-base-qa/`

你可以直接校验和导出它们：

```bash
python workflow/run_agent.py check --run examples/ai-coding-agent
python workflow/run_agent.py export --run examples/ai-coding-agent
```

## 为什么这样拆

- 生成阶段交给 skill，能体现 Codex 的 prompt / skill / workflow 能力
- 页数、页型、字数、Marp 语法这类确定性规则交给脚本，更稳定也更容易解释
- 搜索不单独做工具包装，而是作为 Codex 的内置能力嵌入 skill，并通过 `validate_research.py` 做确定性校验
- 链路追踪采用结构化日志 + HTML 渲染，便于演示状态流转和质量门

## 当前边界

- `run_agent.py` 不会直接替代 Codex 生成内容，它负责初始化、主题选择、校验、导出和链路渲染
- skill 阶段的标准链路追踪依赖技能正文中的 `run_agent.py mark` 调用约定
- `trace_event.py` 保留为低层调试和非标准事件补写工具
- 如果本机没有可用浏览器，Marp CLI 的 `pptx` 导出可能失败，脚本会给出明确提示
- 新建 run 默认强制使用搜索；老示例保留历史策略以便回放
