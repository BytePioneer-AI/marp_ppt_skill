

## 设计思路

本项目采用 **3 段式 Skill 编排设计**：一个主编排 skill 负责解析用户需求、读取配置、推荐主题、组织研究信息，并驱动后续流程；另外两个 skill 分别负责 **6 页大纲生成与校验**、以及 **页面内容生成、Marp 组装、校验和 pptx 导出**。
 在内容生成过程中，Agent 会针对关键名词进行 **联网搜索**，补强背景定义、流程拆解和价值表达，避免完全依赖主观生成。
 在页面呈现上，项目参考了 **front-skill 的页面设计思路**，通过 theme、page rules 和 Marp/HTML 结构优化版式表现。
 此外，项目实现了 **链路跟踪能力**，可记录 Agent 在每一步的输入、产物、状态和关键决策，便于回溯整个生成过程。

支持 Claude Code、Codex。



## 说明⽂档

1. **你使⽤了哪些 AI 编排/开发⼯具** / **这些⼯具分别帮助你完成了什么**

利用Gemini提供最初设计思路，利用Claude Code、Codex完成后续Skill和脚本开发。

3. **你的 Agent 是怎么编排的**

整体采用串行的三段式流程：
- 第一阶段由 `marp-agent-main` 负责解析用户输入、读取配置、生成 `brief.json`、推荐 theme，并记录 research 信息。
- 第二阶段由 `marp-outline` 基于已确认 theme 生成固定 6 页的 `outline.json`，并先执行结构校验。
- 第三阶段由 `marp-content` 将 outline 扩展为 `slides.json`，组装 `deck.md`，再执行内容校验和 Marp 校验，最后导出 `deck.pptx`。

整个链路的核心产物依次为：`brief.json` → `outline.json` → `slides.json` → `deck.md` → `deck.pptx`。

4. **你如何做流程控制和输出质量控制**

流程控制主要通过几个关键 gate 实现：
- 用户未选择 theme，不允许进入下游生成。
- `outline.json` 未通过校验，不允许进入 content 阶段。
- `slides.json` 和 `deck.md` 未通过校验，不允许导出 pptx。

输出质量控制主要依赖以下机制：
- 固定 6 页和固定页型顺序，避免结构漂移。
- 联网搜索增强背景、流程和价值表达，避免内容过于空泛。
- `validate_outline.py` 检查大纲结构。
- `validate_slides.py` 检查页面内容结构。
- `validate_marp.py` 检查 Marp 语法和最终 Markdown 可用性。
- 导出前必须通过校验，确保最终交付物不是只停留在 markdown 阶段。

5. **如果继续优化，你会怎么做**

   **优先-增强可观测性**：把 trace 从事件日志扩展为更完整的执行看板，直接展示每一步的输入、产物、状态和关键决策，再根据最终效果和观测结果持续优化整体流程。

   **补充背景图节点**：首页背景和其他页面背景图片的生成或配置节点，进一步提升成品的视觉表现力。

   **引入子 Agent**：尝试引入子 Agent 来承接部分独立流程节点。

   **完善参考模板**：当前主要通过提示词和 CSS 配置模板，后续更适合接入已有图片素材、版式元素和成熟模板资源，提升实际落地效果。



# Marp PPT 生成 Agent：当前 Skill 流程编排说明

## 1. 整体目标

当前实现将 Marp PPT 生成拆成 3 个独立 skill，形成一个明确的多阶段工作流，而不是单轮 prompt：

1. `marp-agent-main`：解析需求、推荐主题、补充研究信息、等待用户选主题
2. `marp-outline`：基于已确认主题生成 6 页大纲并校验
3. `marp-content`：生成每页内容、组装 Marp Markdown、校验并导出 pptx

- 不是单轮 prompt
- 有明确阶段拆分
- 有流程控制
- 有独立模块
- 以 skill / workflow / config 为主，代码为辅助

---

## 2. 当前编排结构

### 2.1 入口 skill：`marp-agent-main`

职责：
- 解析用户 brief，提取 `topic` / `audience` / `tone` / `constraints` / `keywords`
- 读取配置：
  - `configs/page_rules.yaml`
  - `configs/themes.yaml`
  - `configs/generation_rules.yaml`
- 生成中间产物：
  - `brief.json`
  - `theme-options.md`
  - `research_notes.md`
- 强制先做一次 web search，补强背景、流程拆解或价值表达
- 要求用户显式选择 theme
- 在用户未选 theme 之前，禁止进入下游生成

### 2.2 大纲生成 skill：`marp-outline`

职责：
- 读取：
  - `brief.json`
  - `research_notes.md`
  - 配置文件
- 检查 `selected_theme` 是否存在
- 按固定顺序生成 `outline.json`
- 执行 `python scripts/validate_outline.py <outline.json>` 做校验
- 校验通过后，才允许交给 `marp-content`

固定页顺序：
1. `cover`
2. `background`
3. `solution`
4. `flow`
5. `value`
6. `summary`

### 2.3 内容生成 skill：`marp-content`

职责：
- 读取：
  - `brief.json`
  - `outline.json`
  - `research_notes.md`
  - 配置文件
- 生成：
  - `slides.json`
  - `deck.md`
- 校验：
  - `python scripts/validate_slides.py <slides.json>`
  - `python scripts/validate_marp.py <deck.md>`
- 校验通过后执行导出：
  - `python workflow/run_agent.py export --run <run-dir>`
- 最终产出 `deck.pptx`

这里明确区分了：
- `deck.md`：中间产物
- `deck.pptx`：最终交付物

---

## 3. 当前工作流主链路

### 3.1 流程图

```mermaid
flowchart TD
    A[用户输入主题 / audience / style] --> B[触发 skill: marp-agent-main]
    B --> B1[读取 configs/page_rules.yaml]
    B --> B2[读取 configs/themes.yaml]
    B --> B3[读取 configs/generation_rules.yaml]
    B --> B4[调用 web search]
    B --> B5[生成 brief.json]
    B --> B6[生成 theme-options.md]
    B --> B7[生成 research_notes.md]
    B7 --> C{用户是否已选择 theme?}
    C -- 否 --> C1[停止并等待用户确认]
    C -- 是 --> D[调用脚本: workflow/run_agent.py select-theme]
    D --> E[触发 skill: marp-outline]
    E --> E1[读取 brief.json / research_notes.md / configs]
    E1 --> E2[生成 outline.json]
    E2 --> E3[调用脚本: scripts/validate_outline.py]
    E3 --> F{大纲校验是否通过?}
    F -- 否 --> F1[记录 outline-failed 并停止]
    F -- 是 --> G[触发 skill: marp-content]
    G --> G1[读取 brief.json / outline.json / research_notes.md / configs]
    G1 --> G2[生成 slides.json]
    G2 --> G3[生成 deck.md]
    G3 --> G4[调用脚本: scripts/validate_slides.py]
    G4 --> G5[调用脚本: scripts/validate_marp.py]
    G5 --> H{内容与 Marp 校验是否通过?}
    H -- 否 --> H1[记录 content-failed 并停止]
    H -- 是 --> I[调用脚本: workflow/run_agent.py export]
    I --> J[输出最终 deck.pptx]
```

### 3.2 直线型原子流程图



```mermaid
flowchart TB
    A1[用户输入主题 / 提供 topic、audience、style] --> A2[解析用户需求 / 提取主题、受众、风格、约束]
    A2 --> A3[读取 page_rules.yaml / 获取固定 6 页结构、页类型和页面规则]
    A3 --> A4[读取 themes.yaml / 获取可选主题及其风格映射]
    A4 --> B1[读取 generation_rules.yaml / 获取生成约束、字数和写作规则]
    B1 --> B2[执行 web search / 补强背景、流程拆解或价值表达]
    B2 --> B3[生成 brief.json / 固化本次任务的结构化输入]
    B3 --> B4[生成 theme-options.md / 输出候选主题与推荐理由]
    B4 --> C1[生成 research_notes.md / 记录检索结论与采用依据]
    C1 --> C2[用户选择 theme / 确认最终视觉风格]
    C2 --> C3[调用 run_agent.py select-theme / 将所选主题写回 brief.json]
    C3 --> C4[读取 brief.json / 获取完整且已确认的任务上下文]
    C4 --> D1[读取 research_notes.md / 获取可用于大纲的研究信息]
    D1 --> D2[生成 outline.json / 产出 6 页演示文稿大纲]
    D2 --> D3[调用 validate_outline.py / 校验页数、顺序和字段完整性]
    D3 --> D4[读取 outline.json / 获取已通过校验的大纲输入]
    D4 --> E1[读取 brief.json / 获取主题、受众、风格等生成条件]
    E1 --> E2[读取 research_notes.md / 获取内容增强所需的事实依据]
    E2 --> E3[生成 slides.json / 产出每页结构化内容块]
    E3 --> E4[生成 deck.md / 组装最终 Marp Markdown]
    E4 --> F1[调用 validate_slides.py / 校验页面内容结构是否合法]
    F1 --> F2[调用 validate_marp.py / 校验 Marp 语法和版式输出]
    F2 --> F3[调用 run_agent.py export / 将 deck.md 导出为 PPTX]
    F3 --> F4[输出 deck.pptx / 产出最终可交付演示文件]
```

### 3.3 主链路说明

整体流程如下：

```text
用户需求
  ↓
marp-agent-main
  ├─ brief.json
  ├─ theme-options.md
  └─ research_notes.md
  ↓（用户选 theme）
workflow/run_agent.py select-theme
  ↓
marp-outline
  ├─ outline.json
  └─ validate_outline.py
  ↓
marp-content
  ├─ slides.json
  ├─ deck.md
  ├─ validate_slides.py
  ├─ validate_marp.py
  └─ workflow/run_agent.py export
  ↓
deck.pptx
```

也就是：

`brief.json` → `outline.json` → `slides.json` → `deck.md` → `deck.pptx`

这是一个逐步收敛的产物链路。

---

## 4. Skill 触发关系

### 4.1 触发顺序

1. 用户输入生成需求时，先触发 `marp-agent-main`
2. 用户明确选择 theme 后，进入 `marp-outline`
3. `outline.json` 校验通过后，进入 `marp-content`
4. `marp-content` 完成校验后执行导出，生成 `deck.pptx`

### 4.2 Skill 间的依赖关系

- `marp-agent-main` 是工作流入口
- `marp-outline` 依赖：
  - `brief.json`
  - `research_notes.md`
  - `selected_theme`
- `marp-content` 依赖：
  - `brief.json`
  - `outline.json`
  - `research_notes.md`

换句话说，当前 workflow 是一个串行、有状态传递的编排链路，而不是 3 个彼此独立的 prompt。

---

## 5. 每个 skill 用到的 tool、配置和脚本

### 5.1 `marp-agent-main`

**主要用途**
- 解析用户需求
- 组织初始状态
- 推荐 theme
- 触发 research
- 等待用户确认 theme

**读取的配置**
- `configs/page_rules.yaml`
- `configs/themes.yaml`
- `configs/generation_rules.yaml`

**使用的 tool**
- Claude Code 内置 web search
- 文件读写能力（生成 `brief.json`、`theme-options.md`、`research_notes.md`）

**使用的脚本**
- `workflow/run_agent.py select-theme --run <run-dir> --theme <theme-id>`
- `workflow/run_agent.py mark --run <run-dir> --event <event-id>`
- 低层调试时可用：`scripts/trace_event.py`

**输出产物**
- `brief.json`
- `theme-options.md`
- `research_notes.md`

### 5.2 `marp-outline`

**主要用途**
- 基于确认后的 brief 生成固定 6 页大纲
- 校验结构是否合法

**读取的配置**
- `configs/page_rules.yaml`
- `configs/generation_rules.yaml`

**使用的 tool**
- 文件读取能力（读取 `brief.json`、`research_notes.md`）
- 可选 web search（当 `search_mode: required` 且 research 不足时）
- 文件写入能力（生成 `outline.json`）

**使用的脚本**
- `scripts/validate_outline.py <outline.json>`
- `workflow/run_agent.py mark --run <run-dir> --event outline-started`
- `workflow/run_agent.py mark --run <run-dir> --event outline-completed`
- `workflow/run_agent.py mark --run <run-dir> --event outline-failed`

**输出产物**
- `outline.json`

### 5.3 `marp-content`

**主要用途**
- 把 outline 扩展为结构化页面内容
- 组装 Marp Markdown
- 校验并导出 pptx

**读取的配置**
- `configs/page_rules.yaml`
- `configs/themes.yaml`
- `configs/generation_rules.yaml`

**使用的 tool**
- 文件读取能力（读取 `brief.json`、`outline.json`、`research_notes.md`）
- 可选 web search（当 `search_mode: required` 且 research 不足时）
- 文件写入能力（生成 `slides.json`、`deck.md`）

**使用的脚本**
- `scripts/validate_slides.py <slides.json>`
- `scripts/validate_marp.py <deck.md>`
- `workflow/run_agent.py export --run <run-dir>`
- `workflow/run_agent.py mark --run <run-dir> --event content-started`
- `workflow/run_agent.py mark --run <run-dir> --event content-completed`
- `workflow/run_agent.py mark --run <run-dir> --event content-failed`

**输出产物**
- `slides.json`
- `deck.md`
- `deck.pptx`

---

