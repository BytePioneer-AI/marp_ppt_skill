# Demo Script

## 1. 开场

- 这是一个面向面试作业的 Marp PPT Agent
- 核心目标不是写一个大程序，而是展示如何用 Codex 的 skill、workflow、config 来组织 Agent

## 2. 仓库结构

- 展示 `.agents/skills/`
- 展示 `configs/`
- 展示 `scripts/`
- 展示 `workflow/`
- 展示 `examples/`

## 3. 跑一个新任务

执行：

```bash
python workflow/run_agent.py init ^
  --slug demo-run ^
  --request "帮我做一份 6 页 PPT，主题是 AI Coding Agent 在研发团队中的落地价值" ^
  --audience "技术管理者" ^
  --tone "专业简洁"
```

说明输出：

- `brief.json`
- `theme-options.md`
- `research_notes.md`

## 4. 展示技能分工

- `marp-agent-main` 负责理解需求和推荐主题
- `marp-outline` 负责大纲
- `marp-content` 负责页面内容和 Marp 组装

强调：

- 搜索不是单独的模块
- 而是 skill 在需要事实支撑时直接调用 Codex 内置搜索

## 5. 展示样例结果

- 打开 `examples/ai-coding-agent/outline.json`
- 打开 `examples/ai-coding-agent/slides.json`
- 打开 `examples/ai-coding-agent/deck.md`
- 打开 `examples/ai-coding-agent/deck.pptx`

再展示第二个例子：

- `examples/knowledge-base-qa/`

## 6. 展示质量控制

执行：

```bash
python workflow/run_agent.py check --run examples/ai-coding-agent
python workflow/run_agent.py export --run examples/ai-coding-agent
```

说明：

- 大纲校验
- 结构化内容校验
- Marp 校验
- `pptx` 导出

## 7. 收尾

- 这是一个配置驱动、分阶段、可验证的 Agent
- 生成交给 skill
- 规则交给脚本
- 导出交给 Marp CLI

