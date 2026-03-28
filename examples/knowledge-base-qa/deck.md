---
marp: true
paginate: true
theme: default
style: |
  :root {
    --bg: #f0fdfa;
    --ink: #134e4a;
    --muted: #0f766e;
    --line: #99f6e4;
    --accent: #0f766e;
    --accent-soft: #ccfbf1;
    --panel: #ffffff;
    --cover: #115e59;
  }
  section {
    font-family: "Aptos", "Segoe UI", sans-serif;
    background: var(--bg);
    color: var(--ink);
    padding: 48px;
  }
  section h1, section h2, section h3 {
    font-family: "Aptos", "Segoe UI", sans-serif;
    margin-bottom: 10px;
  }
  section.cover {
    background: linear-gradient(135deg, #115e59 0%, #0f766e 70%, #5eead4 100%);
    color: #ffffff;
  }
  .eyebrow {
    color: var(--muted);
    font-size: 20px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 14px;
  }
  section.cover .eyebrow {
    color: #ccfbf1;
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
    box-shadow: 0 10px 24px rgba(15, 118, 110, 0.08);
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

<div class="eyebrow">Customer Solution Brief</div>

# 企业知识库问答系统

## 让客户和员工更快获得可信答案

<div class="lede">
把分散的文档、FAQ 和业务规则转成统一问答入口，提升服务体验和知识复用。
</div>

关键词：自助服务、统一知识、回答一致性

---

<div class="eyebrow">Background</div>

## 客户为什么先问不到答案

<div class="cols">
  <div class="card"><strong>知识分散</strong><br />内容散落在 FAQ、产品文档、培训资料和群消息里，用户不知道从哪里开始找。</div>
  <div class="card"><strong>口径不一</strong><br />即使搜到内容，也常常版本不一、口径不一，体验不稳定。</div>
  <div class="card"><strong>重复咨询</strong><br />重复问答挤占客服和实施团队时间，客户等待更久。</div>
  <div class="card"><strong>能力沉淀不足</strong><br />如果没有统一问答入口，企业积累下来的知识就无法形成服务能力。</div>
</div>

---

<div class="eyebrow">Solution</div>

## 方案由三层能力组成

<div class="cards-3">
  <div class="card"><strong>知识治理层</strong><br />汇聚文档、FAQ 和制度内容，建立更新规则、标签和权限边界。</div>
  <div class="card"><strong>检索理解层</strong><br />把自然语言问题映射到最相关的知识片段，降低搜不到和搜不准。</div>
  <div class="card"><strong>服务触达层</strong><br />通过客服工作台、门户或机器人，把答案稳定送到用户面前。</div>
</div>

<div class="closing">
系统价值来自知识治理和服务闭环，不只是前端多了一个聊天框。
</div>

---

<div class="eyebrow">Flow</div>

## 从提问到回复的服务链路

<div class="flow">
  <div class="step"><div class="step-number">Step 1</div><strong>用户提问</strong><br />客户或员工以自然语言描述问题，不需要先理解目录结构。</div>
  <div class="step"><div class="step-number">Step 2</div><strong>知识召回</strong><br />系统在权限范围内检索最相关内容，并识别问题意图。</div>
  <div class="step"><div class="step-number">Step 3</div><strong>回答生成</strong><br />按统一口径组织答案，必要时附带步骤、链接和出处。</div>
  <div class="step"><div class="step-number">Step 4</div><strong>升级兜底</strong><br />若答案不确定或超出权限，自动转人工并保留上下文。</div>
</div>

---

<div class="eyebrow">Value</div>

## 客户和业务都能感知的收益

<div class="cards-3">
  <div class="card"><strong>体验</strong><br />用户更快获得一致答案，减少来回追问，提升自助服务完成率。</div>
  <div class="card"><strong>运营</strong><br />客服和实施团队减少重复答疑，把时间投入到复杂场景和高价值客户。</div>
  <div class="card"><strong>资产</strong><br />企业知识从静态文档转成可服务、可追踪、可持续优化的能力。</div>
</div>

---

<div class="eyebrow">Summary</div>

## 先做可控闭环再逐步扩展

- 先从一个明确场景切入，例如客户 FAQ、自助支持或内部知识问答
- 优先建立内容更新、权限控制和人工兜底机制，保证答案可信可控
- 在稳定运行后，再扩展到更多渠道、语种和业务流程

<div class="closing">
企业知识库问答系统的关键不是回答得多快，而是把正确答案稳定送到正确的人。
</div>

