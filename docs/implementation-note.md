# Implementation Note

## 1. 使用了哪些 AI 编排/开发工具

- Codex repo-local skills
- Codex 内置搜索能力
- 配置文件驱动的页面规则和主题规则
- Python 脚本做校验和导出
- Marp CLI 做 `markdown -> pptx` 转换

## 2. 这些工具分别做了什么

- `marp-agent-main`
  - 解析用户短需求
  - 给出 3 个主题样式候选
- `marp-outline`
  - 生成固定 6 页大纲
  - 在生成前强制触发至少一次搜索
- `marp-content`
  - 生成每页结构化内容
  - 组装最终 Marp Markdown
- `scripts/*.py`
  - 做页数、页型、标题、长度和 Marp 基础语法校验
  - 执行 `pptx` 导出

## 3. Agent 是怎么编排的

整体流程是：

1. 初始化 run 目录，生成 `brief.json` 和 `theme-options.md`
2. 用户选择主题
3. 生成 `outline.json`
4. 运行 `validate_outline.py`
5. 生成 `slides.json` 和 `deck.md`
6. 运行 `validate_slides.py` 和 `validate_marp.py`
7. 导出 `deck.pptx`

它不是单轮 prompt，而是一个分阶段、有中间状态、有失败回退点的流程。

## 4. 哪些地方是配置驱动，哪些地方是手写实现

### 配置驱动

- `configs/page_rules.yaml`
  - 固定 6 页顺序
  - 每页目标和推荐布局
  - 标题和文本长度限制
- `configs/themes.yaml`
  - 主题样式候选
  - 色板、字体和适用场景
- `configs/generation_rules.yaml`
  - 产物契约
  - 强制搜索策略
  - 质量门

### 手写实现

- `workflow/run_agent.py`
  - 初始化 run
  - 生成主题候选文件
  - 串联校验和导出
- `scripts/*.py`
  - 规则校验
  - Marp 导出
  - 研究记录校验

## 5. 如何做流程控制和质量控制

流程控制主要靠：

- 固定产物路径
- 分阶段输出
- 校验失败即停止，不直接导出

质量控制主要靠：

- 大纲必须是固定 6 页且顺序不能变
- 页面标题不能重复
- 单页文本长度有限制
- Marp frontmatter 必须有效
- 搜索记录要求写入 `research_notes.md`
- `search_mode: required` 时，没有真实 Query / Adopted / Ignored 记录就不能通过 `check`

## 6. 如果继续优化

- 接入自动化截图检查，增加视觉 QA
- 把主题选择做成交互式表单或命令行选择
- 给 `slides.json` 增加更严格的 schema
- 在内容阶段加入按页重试，而不是整体重跑
- 补充更多行业模板和版式
