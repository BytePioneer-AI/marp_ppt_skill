---
marp: true
theme: default
size: 16:9
paginate: true
style: |
  :root {
    --ink: #1f2937;
    --ink-strong: #111827;
    --muted: #6b7280;
    --line: #cbd5e1;
    --surface: #f9fafb;
    --surface-strong: #f3f4f6;
    --accent: #f59e0b;
    --accent-soft: #fff7ed;
    --cover-top: #111827;
    --cover-bottom: #1f2937;
  }

  * {
    box-sizing: border-box;
  }

  section {
    font-family: "Aptos", "Microsoft YaHei", sans-serif;
    background: var(--surface);
    color: var(--ink);
    padding: 52px 60px 44px;
    line-height: 1.35;
  }

  section::after {
    font-size: 13px;
    color: #94a3b8;
  }

  h1,
  h2,
  h3 {
    font-family: "Bahnschrift", "Microsoft YaHei", sans-serif;
    color: var(--ink-strong);
    letter-spacing: 0.02em;
    margin: 0;
  }

  h1 {
    font-size: 34px;
    line-height: 1.18;
    margin-bottom: 18px;
  }

  h2 {
    font-size: 28px;
    line-height: 1.18;
    margin-bottom: 14px;
  }

  h3 {
    font-size: 18px;
    margin-bottom: 8px;
  }

  p,
  li,
  div {
    font-size: 16px;
  }

  strong {
    color: var(--ink-strong);
  }

  .eyebrow {
    display: inline-block;
    padding: 5px 10px;
    border: 1px solid rgba(31, 41, 55, 0.22);
    color: var(--muted);
    font-size: 12px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 14px;
  }

  .lead {
    margin-bottom: 16px;
    color: var(--muted);
    font-size: 17px;
  }

  section.cover {
    background: linear-gradient(180deg, var(--cover-top) 0%, var(--cover-bottom) 100%);
    color: #f9fafb;
  }

  section.cover::after {
    display: none;
  }

  section.cover h1 {
    color: #ffffff;
    width: 78%;
  }

  section.cover .eyebrow {
    color: var(--accent);
    border-color: rgba(245, 158, 11, 0.45);
  }

  .hero-sub {
    width: 84%;
    color: #e5e7eb;
    font-size: 18px;
    line-height: 1.5;
    margin-bottom: 24px;
  }

  .hero-grid {
    display: grid;
    grid-template-columns: 1.15fr 0.95fr;
    gap: 16px;
    align-items: stretch;
  }

  .hero-card {
    border: 1px solid rgba(255, 255, 255, 0.14);
    background: rgba(255, 255, 255, 0.06);
    padding: 18px 20px;
    min-height: 182px;
  }

  .hero-card.accent-card {
    border-color: rgba(245, 158, 11, 0.45);
    background: rgba(245, 158, 11, 0.08);
  }

  .hero-card .label {
    color: var(--accent);
    font-size: 12px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 10px;
  }

  .hero-card p {
    color: #f3f4f6;
    margin: 0 0 10px;
    font-size: 17px;
  }

  .problem-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    margin-top: 16px;
  }

  .problem-card {
    position: relative;
    background: #ffffff;
    border: 1px solid var(--line);
    padding: 16px 16px 16px 20px;
    min-height: 176px;
    box-shadow: 0 8px 18px rgba(15, 23, 42, 0.06);
  }

  .problem-card::before {
    content: "";
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    width: 6px;
    background: var(--accent);
  }

  .problem-card p {
    margin: 0;
    color: #374151;
    line-height: 1.5;
  }

  .problem-footer {
    margin-top: 16px;
    border: 2px solid var(--ink);
    background: var(--accent-soft);
    padding: 12px 16px;
    font-size: 17px;
  }

  .architecture {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin-top: 18px;
  }

  .module {
    background: #ffffff;
    border: 1.5px solid #9ca3af;
    padding: 14px 14px 12px;
    min-height: 226px;
    box-shadow: 0 8px 18px rgba(15, 23, 42, 0.05);
  }

  .module-no {
    color: var(--accent);
    font-size: 12px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 10px;
  }

  .module ul {
    margin: 0;
    padding-left: 18px;
  }

  .module li {
    margin-bottom: 8px;
    color: #374151;
    font-size: 15px;
  }

  .flow-summary {
    display: inline-block;
    padding: 8px 12px;
    border-left: 6px solid var(--accent);
    background: #ffffff;
    color: #374151;
    font-size: 16px;
    margin-bottom: 14px;
  }

  .flow-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
  }

  .step {
    position: relative;
    background: #ffffff;
    border: 1.5px solid #9ca3af;
    padding: 14px;
    min-height: 178px;
    box-shadow: 0 8px 18px rgba(15, 23, 42, 0.05);
  }

  .step:not(:last-child)::after {
    content: "→";
    position: absolute;
    right: -14px;
    top: 42%;
    color: var(--accent);
    font-size: 26px;
    font-weight: 700;
  }

  .step-no {
    color: var(--accent);
    font-size: 12px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 8px;
  }

  .step p {
    margin: 0;
    color: #374151;
    font-size: 15px;
    line-height: 1.5;
  }

  .decision-rail {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    margin-top: 14px;
  }

  .rail-card {
    background: var(--ink);
    color: #f9fafb;
    border-left: 6px solid var(--accent);
    padding: 12px 14px;
  }

  .rail-card strong {
    display: block;
    color: #ffffff;
    margin-bottom: 6px;
  }

  .rail-card span {
    display: block;
    color: #e5e7eb;
    font-size: 14px;
    line-height: 1.45;
  }

  .value-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    margin-top: 18px;
  }

  .metric-card {
    background: #ffffff;
    border: 1.5px solid var(--line);
    padding: 16px;
    min-height: 148px;
    box-shadow: 0 8px 18px rgba(15, 23, 42, 0.05);
  }

  .metric-card.boundary {
    background: var(--ink);
    border-color: var(--accent);
  }

  .metric-card.boundary h3,
  .metric-card.boundary p {
    color: #f9fafb;
  }

  .metric-card p {
    margin: 0;
    color: #374151;
    line-height: 1.5;
  }

  .summary-grid {
    display: grid;
    grid-template-columns: 1.15fr 0.95fr;
    gap: 16px;
    margin-top: 18px;
    align-items: stretch;
  }

  .checklist {
    background: #ffffff;
    border: 1.5px solid var(--line);
    padding: 16px;
    box-shadow: 0 8px 18px rgba(15, 23, 42, 0.05);
  }

  .check-item {
    position: relative;
    padding: 0 0 0 18px;
    margin-bottom: 12px;
    color: #374151;
    font-size: 16px;
    line-height: 1.45;
  }

  .check-item::before {
    content: "";
    position: absolute;
    left: 0;
    top: 6px;
    width: 8px;
    height: 8px;
    background: var(--accent);
  }

  .callout {
    background: var(--ink);
    color: #f9fafb;
    padding: 18px 20px;
    border-left: 8px solid var(--accent);
  }

  .callout .label {
    color: var(--accent);
    font-size: 12px;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 10px;
  }

  .callout p {
    margin: 0 0 12px;
    color: #f3f4f6;
    line-height: 1.5;
  }

  .summary-note,
  .source-note {
    margin-top: 14px;
    color: var(--muted);
    font-size: 12px;
  }
---
<!-- _class: cover -->

<div class="eyebrow">Internal Review / Graphite Focus</div>

# 客服分诊 Agent 设计方案

<div class="hero-sub">把识别、补资、优先级判断、路由与人工接管前置到统一 Agent。</div>

<div class="hero-grid">
  <div class="hero-card">
    <div class="label">评审重点</div>
    <p>主流程是否闭环</p>
    <p>模块边界是否清晰</p>
    <p>兜底机制是否可执行</p>
  </div>
  <div class="hero-card accent-card">
    <div class="label">覆盖范围</div>
    <p>多渠道接入</p>
    <p>知识检索与补资</p>
    <p>队列路由 / SLA 升级 / 人工回退</p>
  </div>
</div>

---
<!-- _class: background -->

<div class="eyebrow">Background</div>

## 现状痛点与目标

<div class="problem-grid">
  <div class="problem-card">
    <h3>入口割裂</h3>
    <p>IM、邮件、工单、语音分散进入，缺少统一请求模型和上下文。</p>
  </div>
  <div class="problem-card">
    <h3>派单滞后</h3>
    <p>优先级、技能组、补充信息常在人工接单后才确认，首响慢且易误派单。</p>
  </div>
  <div class="problem-card">
    <h3>升级失焦</h3>
    <p>高风险投诉、敏感情绪和超 SLA 请求没有稳定升级路径，依赖个人经验。</p>
  </div>
</div>

<div class="problem-footer"><strong>目标</strong> 在进入人工前，先完成识别、补资、优先级和路由判定。</div>

---
<!-- _class: solution -->

<div class="eyebrow">Solution</div>

## 能力模块拆分

<div class="lead">把“识别”与“执行”解耦，避免把 Agent 设计成一个不可控的大 prompt。</div>

<div class="architecture">
  <div class="module">
    <div class="module-no">01 / Access</div>
    <h3>接入与上下文</h3>
    <ul>
      <li>统一 IM、邮件、工单、语音转写入口</li>
      <li>补齐用户、订单、会话和历史处理记录</li>
    </ul>
  </div>
  <div class="module">
    <div class="module-no">02 / Triage</div>
    <h3>分诊引擎</h3>
    <ul>
      <li>识别意图、语言、情绪和风险等级</li>
      <li>输出优先级、置信度和待补字段</li>
    </ul>
  </div>
  <div class="module">
    <div class="module-no">03 / Orchestration</div>
    <h3>执行编排</h3>
    <ul>
      <li>触发知识问答、补资料、多队列路由</li>
      <li>外部系统流转或人工接管</li>
    </ul>
  </div>
  <div class="module">
    <div class="module-no">04 / Governance</div>
    <h3>治理与观测</h3>
    <ul>
      <li>规则配置、提示词策略和 SLA 控制</li>
      <li>审计日志、效果监控与人工校正闭环</li>
    </ul>
  </div>
</div>

---
<!-- _class: flow -->

<div class="eyebrow">Flow</div>

## 核心分诊流程

<div class="flow-summary">主路径：接入归一 → 分诊判断 → 执行动作 → 人工接管 / 闭环</div>

<div class="flow-grid">
  <div class="step">
    <div class="step-no">01</div>
    <h3>接入归一</h3>
    <p>消息进入后统一成标准请求，并补齐用户与历史记录。</p>
  </div>
  <div class="step">
    <div class="step-no">02</div>
    <h3>分诊判断</h3>
    <p>识别意图、情绪、风险；关键信息缺失时先追问补全。</p>
  </div>
  <div class="step">
    <div class="step-no">03</div>
    <h3>执行动作</h3>
    <p>自助解答、转外部流程、进入目标队列，必要时设置升级。</p>
  </div>
  <div class="step">
    <div class="step-no">04</div>
    <h3>人工接管</h3>
    <p>把摘要、证据、优先级和建议路由一并交给坐席，保留回退入口。</p>
  </div>
</div>

<div class="decision-rail">
  <div class="rail-card">
    <strong>关键判定</strong>
    <span>是否缺字段 / 是否高优 / 是否可自助</span>
  </div>
  <div class="rail-card">
    <strong>兜底策略</strong>
    <span>低置信度、规则冲突、敏感投诉直接转人工</span>
  </div>
</div>

<div class="source-note">参考 Zendesk 的 triage 拆法与 Amazon Connect 的 queue-based routing 公开说明。</div>

---
<!-- _class: value -->

<div class="eyebrow">Value</div>

## 价值与实施边界

<div class="value-grid">
  <div class="metric-card">
    <h3>流程价值</h3>
    <p>把补资料和判优先级前置，减少人工首轮来回确认。</p>
  </div>
  <div class="metric-card">
    <h3>运营价值</h3>
    <p>队列更贴近技能和 SLA，误派单、漏升级与超时风险更可控。</p>
  </div>
  <div class="metric-card">
    <h3>数据价值</h3>
    <p>沉淀分诊标签、补资缺口和回退原因，为流程优化提供依据。</p>
  </div>
  <div class="metric-card boundary">
    <h3>实施边界</h3>
    <p>首期先覆盖高频意图和明确队列，不把复杂协商类问题强行自动化。</p>
  </div>
</div>

<div class="source-note">首期价值主张强调流程清晰度和可控性，不引用未经验证的 ROI 数字。</div>

---
<!-- _class: summary -->

<div class="eyebrow">Summary</div>

## 评审结论与下一步

<div class="summary-grid">
  <div class="checklist">
    <div class="check-item">统一入口与请求模型，把分散渠道先收敛成可判断的标准请求。</div>
    <div class="check-item">识别层和执行层分离，便于规则、模型和人工兜底分别演进。</div>
    <div class="check-item">通过 SLA、审计和回退机制保证方案先可控，再逐步扩范围。</div>
  </div>
  <div class="callout">
    <div class="label">MVP 建议</div>
    <p>3 类高频意图、2 档优先级、1 条人工升级链路、全量审计日志。</p>
    <p>推进顺序：离线标注 → 小流量试运行 → 队列扩容。</p>
  </div>
</div>

<div class="summary-note">本轮评审聚焦：模块边界、规则与模型协同、人工兜底是否清晰。</div>
