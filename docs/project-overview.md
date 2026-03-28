# Project Overview

## 项目定位

这是一个用于生成 6 页 Marp 演示文稿的小型 Agent 项目。

它的设计重点不是“手写一个完整程序”，而是把能力分成四类：

- `skill` 负责生成
- `config` 负责规则
- `script` 负责确定性校验和导出
- `workflow` 负责串联运行

## 顶层目录说明

### `.agents/`

用于放置 repo-local skills。

这个目录体现的是 Codex 侧的“Agent 编排能力”，而不是普通代码目录。当前项目把需要模型参与生成的部分放在这里。

当前下级目录：

- `skills/`
  - 存放 3 个本地 skill：
    - `marp-agent-main/`：主 skill，负责理解需求、推荐主题、组织生成入口
    - `marp-outline/`：大纲 skill，负责固定 6 页大纲生成
    - `marp-content/`：内容 skill，负责每页结构化内容和最终 `deck.md`

### `.claude/`

用于放置本地客户端相关配置。

当前项目里主要是：

- `settings.local.json`
  - 记录本地运行时权限配置
  - 不参与 PPT 生成逻辑
  - 更像开发环境辅助配置

### `configs/`

用于放置配置驱动内容，是整个项目里“规则”和“风格”的核心来源。

当前文件：

- `page_rules.yaml`
  - 定义固定 6 页顺序
  - 定义每页目标、推荐布局和字数限制
- `themes.yaml`
  - 定义主题候选、色板、字体和适用场景
- `generation_rules.yaml`
  - 定义产物契约、搜索策略和质量门
  - 新建 run 默认要求至少一次真实搜索记录

这个目录的作用是把经常变化的规则从 prompt 和脚本里抽离出来，便于说明“哪些部分是配置驱动”。

### `docs/`

用于放置项目说明文档和演示辅助材料。

当前文件：

- `design.md`
  - 说明整体设计思路和模块边界
- `implementation-note.md`
  - 面向作业提交的说明文档
- `demo-script.md`
  - 录屏讲解提纲
- `project-overview.md`
  - 当前这份项目介绍文档

这个目录不参与主流程执行，但直接服务于交付和讲解。

### `assets/`

用于放置不会被模型直接当作正文读取、但会被脚本消费的模板资源。

当前文件：

- `trace-template.html`
  - 链路追踪页面的静态模板
  - `render_trace.py` 会把 `trace.jsonl` 渲染进这个模板，生成每次 run 的 `trace.html`

### `examples/`

用于放置可直接展示的样例结果。

当前包含两组示例：

- `ai-coding-agent/`
- `knowledge-base-qa/`

每组示例都包含：

- `brief.json`
- `theme-options.md`
- `research_notes.md`
- `outline.json`
- `slides.json`
- `deck.md`
- `deck.pptx`
- `trace.jsonl`
- `trace.html`

这个目录的作用是：

- 提供录屏演示素材
- 证明项目输出不是空架子
- 让校验和导出脚本有现成输入可跑

### `runs/`

用于放置每次实际执行时生成的运行目录。

这个目录是 workflow 的运行产物区，不是手写代码目录。执行 `python workflow/run_agent.py init ...` 后，会在这里生成一个新的 run。

典型产物包括：

- `brief.json`
- `theme-options.md`
- `research_notes.md`
- `outline.json`
- `slides.json`
- `deck.md`
- `deck.pptx`
- `trace.jsonl`
- `trace.html`

它的作用是把每次任务的中间状态和最终结果隔离保存，便于追踪和重跑。

### `scripts/`

用于放置确定性脚本。

这里的脚本不负责“写内容”，而是负责模型不适合做、或者需要稳定复现的任务。

当前文件：

- `common.py`
  - 公共读写和配置加载函数
- `trace_utils.py`
  - 链路事件的公共读写能力
- `validate_outline.py`
  - 校验大纲页数、顺序、标题和布局字段
- `validate_slides.py`
  - 校验每页结构化内容、长度和标题重复
- `validate_marp.py`
  - 校验 `deck.md` 的 Marp frontmatter 和基础语法
- `validate_research.py`
  - 校验 `research_notes.md` 是否满足强制搜索要求
- `export_marp.py`
  - 调用 Marp CLI 导出 `pptx`
- `trace_event.py`
  - 追加单条链路事件并刷新 `trace.html`
  - 作为低层链路事件原语存在
- `render_trace.py`
  - 根据 `trace.jsonl` 生成链路追踪页面

这个目录体现的是“规则校验更适合 tool + script，而不是全部做成 skill”。

### `workflow/`

用于放置流程编排层。

当前文件：

- `run_agent.py`
  - 初始化 run 目录
  - 记录用户主题选择
  - 提供统一的 `mark` 入口记录标准链路事件
  - 生成主题候选文件
  - 串联研究校验、内容校验、导出和链路渲染

它不直接替代 skill 写内容，而是承担流程骨架的角色。

## 根目录文件说明

### `README.md`

项目的快速入口文档，包含运行方式、架构概览和示例说明。

### `requirements.txt`

Python 依赖清单。当前主要包含 YAML 解析依赖。

### `.gitignore`

Git 忽略规则。

### `需求.md`

原始面试作业需求文档，是整个项目设计的输入来源。

## 目录之间的关系

可以把整个项目理解成一条流水线：

1. `workflow/` 初始化一次任务
2. `.agents/skills/` 负责生成主题、大纲、页面内容
3. `configs/` 约束生成规则和风格
4. `scripts/` 校验输出、记录链路并导出 `pptx`
5. `runs/` 或 `examples/` 存放最终结果和链路页面
6. `docs/` 负责解释项目是怎么设计和演示的

## 推荐阅读顺序

如果第一次看这个项目，建议按下面顺序打开：

1. `README.md`
2. `docs/project-overview.md`
3. `workflow/run_agent.py`
4. `configs/page_rules.yaml`
5. `.agents/skills/marp-agent-main/SKILL.md`
6. `.agents/skills/marp-outline/SKILL.md`
7. `.agents/skills/marp-content/SKILL.md`
8. `scripts/validate_outline.py`
9. `scripts/validate_slides.py`
10. `examples/ai-coding-agent/`
