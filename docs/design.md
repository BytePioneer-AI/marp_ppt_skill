# Design Notes

## 目标

这份实现刻意保持简单：

- 只保留 3 个生成 skill
- 不额外封装搜索工具
- 用少量脚本处理确定性规则和 Marp 导出

## 责任边界

### Skill

- `marp-agent-main`
  - 解析需求
  - 推荐主题
  - 明确产物路径
- `marp-outline`
  - 生成固定 6 页大纲
  - 在生成前完成并记录至少一次搜索
- `marp-content`
  - 生成每页结构化内容
  - 组装 Marp Markdown

### Script

- `validate_outline.py`
  - 校验 6 页和固定页型
- `validate_slides.py`
  - 校验结构化内容长度和标题重复
- `validate_marp.py`
  - 校验 Marp frontmatter、页数和基础语法风险
- `export_marp.py`
  - 导出 `deck.pptx`

## 为什么不把搜索独立成一个模块

当前作业更适合展示：

- 搜索是内容生成的必备增强能力
- 不是一个需要单独编排的业务模块

因此这里采用：

- skill 在每次 run 中直接使用 Codex 内置搜索
- 研究结果沉淀到 `research_notes.md`
- 用独立校验脚本确认搜索日志真实存在

这样既保留 tool 使用痕迹，也避免过度设计。
