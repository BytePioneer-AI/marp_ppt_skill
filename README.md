# Marp PPT Agent

一个面向面试作业的精简实现：用 Codex repo-local skills 负责内容生成，用确定性脚本负责校验和导出。

项目目录和每个文件夹的含义见 [docs/project-overview.md](docs/project-overview.md)。

## 设计目标

- 固定输出 6 页 Marp PPT
- 先给用户 3 个主题样式候选，并等待用户选择后再继续
- 在需要事实支撑时，允许 skill 直接使用 Codex 内置搜索
- 把规则校验和导出收敛到脚本，避免把一切都塞进 prompt

## 架构

- `main skill`
  - 解析用户需求
  - 推荐 3 个主题样式并等待用户选择
  - 组织后续阶段的输出路径
- `outline skill`
  - 严格按固定 6 页生成大纲
  - 对陌生名词、行业概念、事实性内容按需搜索
- `content skill`
  - 生成每页结构化内容和最终 `deck.md`
  - 对需要案例、趋势、定义的页按需搜索
- `scripts`
  - `validate_outline.py`
  - `validate_slides.py`
  - `validate_marp.py`
  - `export_marp.py`
- `workflow`
  - `run_agent.py` 负责初始化 run 目录、生成主题候选、串联校验与导出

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

初始化后不会自动选择主题，必须先由用户确认一个主题，再继续生成 `outline.json`、`slides.json` 和 `deck.md`。

### 3. 在 Codex 中使用 repo-local skills

推荐顺序：

1. 使用 `marp-agent-main`，根据 `brief.json` 给出 3 个主题样式并确认最终主题
2. 使用 `marp-outline`，生成 `outline.json`
3. 使用 `marp-content`，生成 `slides.json` 和 `deck.md`

三个 skill 都会读取：

- `configs/page_rules.yaml`
- `configs/themes.yaml`
- `configs/generation_rules.yaml`

### 4. 运行校验

```bash
python workflow/run_agent.py check --run runs/ai-coding-agent
```

### 5. 导出 PPTX

```bash
python workflow/run_agent.py export --run runs/ai-coding-agent
```

导出产物默认写入：

- `runs/<slug>/deck.pptx`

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
- 搜索不单独做工具包装，而是作为 Codex 的内置能力嵌入 `outline` 和 `content` 两个 skill

## 当前边界

- `run_agent.py` 不会直接替代 Codex 生成内容，它负责初始化、校验和导出
- 如果本机没有可用浏览器，Marp CLI 的 `pptx` 导出可能失败，脚本会给出明确提示
- 仓库内示例默认不强依赖实时联网搜索
