---
marp: true
paginate: true
theme: default
style: |
  :root {
    --bg: #f8fafc;
    --ink: #0f172a;
    --muted: #475569;
    --line: #cbd5e1;
    --accent: #0ea5e9;
    --accent-soft: #e0f2fe;
    --panel: #ffffff;
    --cover: #0f172a;
  }
  section {
    font-family: "Aptos", "Segoe UI", sans-serif;
    background: var(--bg);
    color: var(--ink);
    padding: 48px;
  }
  section h1, section h2, section h3 {
    font-family: "Aptos Display", "Aptos", sans-serif;
    margin-bottom: 10px;
  }
  section.cover {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 65%, #0ea5e9 100%);
    color: #ffffff;
  }
  .eyebrow {
    color: var(--accent);
    font-size: 20px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 14px;
  }
  section.cover .eyebrow {
    color: #bae6fd;
  }
  .lede {
    font-size: 22px;
    line-height: 1.45;
    max-width: 900px;
  }
  .cols {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 22px;
  }
  .cards-3 {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 18px;
  }
  .card {
    background: var(--panel);
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 18px 20px;
    box-shadow: 0 10px 24px rgba(15, 23, 42, 0.06);
  }
  .card strong {
    color: var(--accent);
  }
  .flow {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 14px;
  }
  .step {
    background: var(--panel);
    border-top: 6px solid var(--accent);
    border-radius: 16px;
    padding: 16px;
    min-height: 180px;
  }
  .step-number {
    font-size: 14px;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.08em;
  }
  .closing {
    margin-top: 24px;
    padding: 18px 22px;
    background: var(--accent-soft);
    border-radius: 16px;
    font-weight: 600;
  }
---
<!-- _class: cover -->

<div class="eyebrow">Engineering Management Brief</div>

# AI Coding Agent 落地价值

## 面向技术管理者的 6 页简报

<div class="lede">
AI Coding Agent 的价值不只是加快编码，而是把上下文、执行和校验接进团队流程。
</div>

关键词：效率提升、质量控制、协同放大

---

<div class="eyebrow">Background</div>

## 团队为何现在需要它

<div class="cols">
  <div class="card"><strong>上下文成本</strong><br />需求澄清、代码阅读和改动理解高度依赖个人经验，切换成本高。</div>
  <div class="card"><strong>评审瓶颈</strong><br />评审阶段容易卡在重复说明、局部修补和回归确认。</div>
  <div class="card"><strong>工具边界</strong><br />单点补全工具只能提速局部动作，难覆盖端到端链路。</div>
  <div class="card"><strong>管理视角</strong><br />真正需要的是把高频认知劳动制度化，而不是只让个人写代码更快。</div>
</div>

---

<div class="eyebrow">Solution</div>

## 落地方案不是加一个工具

<div class="cards-3">
  <div class="card"><strong>上下文层</strong><br />统一接入代码库、任务单、设计文档和团队规范，减少反复解释。</div>
  <div class="card"><strong>执行层</strong><br />支持阅读、改写、测试、生成说明和提交建议，把碎片动作串成流程。</div>
  <div class="card"><strong>校验层</strong><br />加入规则、测试和交付门槛，让输出更稳定可控。</div>
</div>

<div class="closing">
落地重点不是模型能力本身，而是把 Agent 接进现有工程机制和责任边界。
</div>

---

<div class="eyebrow">Flow</div>

## 从需求到合并的协同闭环

<div class="flow">
  <div class="step"><div class="step-number">Step 1</div><strong>理解任务</strong><br />读取需求、历史改动和相关模块，先把问题边界说清楚。</div>
  <div class="step"><div class="step-number">Step 2</div><strong>生成候选方案</strong><br />给出实现路径、影响范围和潜在风险，帮助开发者快速决策。</div>
  <div class="step"><div class="step-number">Step 3</div><strong>执行与验证</strong><br />完成改动、运行测试、检查规范，把失败反馈回流程。</div>
  <div class="step"><div class="step-number">Step 4</div><strong>进入评审</strong><br />补全变更说明、风险点和验证结果，降低 reviewer 的理解门槛。</div>
</div>

---

<div class="eyebrow">Value</div>

## 价值体现在三个层面

<div class="cards-3">
  <div class="card"><strong>效率</strong><br />压缩阅读、解释和样板改写时间，让关键人把精力放在判断和取舍上。</div>
  <div class="card"><strong>质量</strong><br />把测试、规范检查和交付说明前移，减少靠评审兜底的返工。</div>
  <div class="card"><strong>组织</strong><br />把经验沉淀成可复用流程，新成员能更快进入团队工作方式。</div>
</div>

---

<div class="eyebrow">Summary</div>

## 从试点走向团队能力

- 先选一个高频、规则清晰的场景试点，例如评审前自检或变更说明生成
- 同步定义度量口径，例如交付周期、评审耗时、返工率和说明完整度
- 把成功经验沉淀为规范、skill 和 workflow，而不是停留在个人使用习惯

<div class="closing">
当 Agent 被编排进流程，它才会从个人效率工具变成团队能力底座。
</div>

