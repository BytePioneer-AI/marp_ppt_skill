---
marp: true
theme: default
paginate: true
size: 16:9
html: true
style: |
  :root {
    --bg: #f9fafb;
    --surface: #ffffff;
    --surface-2: #eef2f7;
    --ink: #111827;
    --muted: #4b5563;
    --line: #cbd5e1;
    --line-strong: #1f2937;
    --accent: #f59e0b;
    --accent-soft: rgba(245, 158, 11, 0.12);
    --cover-1: #111827;
    --cover-2: #374151;
  }

  section {
    font-family: Aptos, "Segoe UI", sans-serif;
    background: linear-gradient(180deg, #f9fafb 0%, #eef2f7 100%);
    color: var(--ink);
    padding: 56px 68px 54px;
    position: relative;
  }

  section::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 10px;
    background: linear-gradient(90deg, var(--line-strong) 0%, var(--accent) 82%, transparent 82%);
  }

  h1, h2, h3 {
    font-family: Bahnschrift, "Aptos Display", sans-serif;
    margin: 0;
    letter-spacing: 0.2px;
  }

  h1 {
    font-size: 42px;
    line-height: 1.08;
    max-width: 78%;
  }

  h2 {
    font-size: 30px;
    line-height: 1.12;
    margin-bottom: 12px;
  }

  h3 {
    font-size: 15px;
    line-height: 1.2;
    margin-bottom: 8px;
  }

  p, li, strong, span {
    font-size: 16px;
    line-height: 1.45;
  }

  .eyebrow,
  .meta-label {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 1.6px;
    color: var(--accent);
    font-weight: 700;
  }

  .lead,
  .section-intro,
  .caption {
    color: var(--muted);
    margin: 12px 0 0;
    max-width: 88%;
    font-size: 18px;
    line-height: 1.45;
  }

  .cover {
    background: radial-gradient(circle at 78% 20%, rgba(245, 158, 11, 0.18), transparent 30%),
      linear-gradient(135deg, var(--cover-1) 0%, var(--cover-2) 100%);
    color: #f8fafc;
  }

  .cover::before {
    height: 100%;
    width: 18px;
    background: linear-gradient(180deg, var(--accent) 0%, rgba(245, 158, 11, 0.2) 100%);
  }

  .cover .lead,
  .cover .caption {
    color: #d1d5db;
    max-width: 76%;
  }

  .cover-meta {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    margin-top: 26px;
  }

  .meta-card,
  .card,
  .stack-item,
  .step,
  .check-item {
    background: var(--surface);
    border: 1px solid var(--line);
    border-left: 5px solid var(--accent);
    padding: 14px 16px;
    box-sizing: border-box;
  }

  .cover .meta-card {
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(255, 255, 255, 0.18);
    color: #f8fafc;
  }

  .cover .meta-card strong {
    display: block;
    margin-top: 6px;
    font-size: 17px;
    line-height: 1.35;
  }

  .card-grid {
    display: grid;
    gap: 14px;
    margin-top: 18px;
  }

  .card-grid.three {
    grid-template-columns: repeat(3, 1fr);
  }

  .card-grid.two {
    grid-template-columns: repeat(2, 1fr);
  }

  .card p,
  .stack-item p,
  .step p,
  .check-item p,
  .callout p,
  .final-callout p {
    margin: 0;
    color: var(--muted);
    font-size: 15px;
    line-height: 1.42;
  }

  .callout {
    margin-top: 16px;
    padding: 14px 18px;
    background: #1f2937;
    color: #f8fafc;
    border-left: 8px solid var(--accent);
  }

  .callout p {
    color: #e5e7eb;
  }

  .stack {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin-top: 18px;
  }

  .stack-item {
    min-height: 168px;
    position: relative;
    padding-top: 18px;
  }

  .stack-item::before {
    content: "";
    position: absolute;
    top: 0;
    left: 16px;
    right: 16px;
    height: 2px;
    background: var(--line-strong);
  }

  .timeline {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin-top: 18px;
    align-items: stretch;
  }

  .step {
    min-height: 154px;
    position: relative;
    border-left-width: 0;
    border-top: 5px solid var(--accent);
  }

  .step .step-no {
    display: inline-flex;
    width: 26px;
    height: 26px;
    border-radius: 999px;
    background: var(--line-strong);
    color: #fff;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 10px;
  }

  .rail-note {
    margin-top: 14px;
    display: grid;
    grid-template-columns: 1.35fr 1fr;
    gap: 14px;
  }

  .rail {
    border: 1px solid var(--line);
    background: var(--surface-2);
    padding: 12px 16px;
  }

  .rail strong {
    display: block;
    margin-bottom: 6px;
    font-size: 15px;
  }

  .rail p {
    margin: 0;
    color: var(--muted);
    font-size: 14px;
    line-height: 1.42;
  }

  .value-grid .card:last-child {
    background: #1f2937;
    border-color: #111827;
  }

  .value-grid .card:last-child h3,
  .value-grid .card:last-child p {
    color: #f8fafc;
  }

  .summary-grid {
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    gap: 18px;
    margin-top: 18px;
  }

  .checklist {
    display: grid;
    gap: 12px;
  }

  .check-item {
    border-left-width: 0;
    border-top: 4px solid var(--accent);
  }

  .final-callout {
    background: linear-gradient(180deg, #1f2937 0%, #111827 100%);
    color: #f8fafc;
    padding: 18px 20px;
    border-left: 8px solid var(--accent);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }

  .final-callout p {
    color: #e5e7eb;
    font-size: 18px;
    line-height: 1.48;
  }

  .foot {
    margin-top: 10px;
    font-size: 11px;
    color: #94a3b8;
  }
---

<!-- _class: cover -->
<div class="eyebrow">Open-source agent gateway</div>
<h1>OpenClaw 能力全景</h1>
<p class="lead">一个 self-hosted Gateway，把 WhatsApp、Telegram、Discord、iMessage 等聊天入口接到同一 AI Agent。</p>

<div class="cover-meta">
  <div class="meta-card">
    <span class="meta-label">Keywords</span>
    <strong>multi-channel / agent-native / open source</strong>
  </div>
  <div class="meta-card">
    <span class="meta-label">For</span>
    <strong>希望通过熟悉消息入口调度个人助手、工具与设备能力的开发者</strong>
  </div>
</div>

<p class="foot">Sources: docs.openclaw.ai</p>

---

<!-- _class: section problem -->
## 为什么是 OpenClaw
<p class="section-intro">问题不是再做一个聊天壳，而是让个人 AI 助手既能随处可达，又保留控制权。</p>

<div class="card-grid three">
  <div class="card">
    <h3>入口分散</h3>
    <p>高频触达发生在 WhatsApp、Telegram、Discord、iMessage 等现成聊天入口，而不是新的专用界面。</p>
  </div>
  <div class="card">
    <h3>控制权不足</h3>
    <p>完全托管方案虽然方便，但会削弱对会话、记忆、配置和 workspace 的控制。</p>
  </div>
  <div class="card">
    <h3>能力难复用</h3>
    <p>如果渠道、模型和工具各自分散，个人助手很难形成稳定的控制平面。</p>
  </div>
</div>

<div class="callout">
  <p>OpenClaw 的回答是在中间放一个 Gateway，统一接入、统一路由、统一能力编排；同时明确本地状态与外部服务的边界。</p>
</div>

---

<!-- _class: section architecture -->
## 平台能力分层
<p class="section-intro">OpenClaw 的核心价值不在单个功能，而在它把入口、运行时、扩展和设备能力组织成一个可控系统。</p>

<div class="stack">
  <div class="stack-item">
    <h3>Gateway</h3>
    <p>统一接入渠道，按 bindings、accountId、sender 路由，并承接会话状态。</p>
  </div>
  <div class="stack-item">
    <h3>Agent Runtime</h3>
    <p>在独立 workspace 运行 agent，加载 AGENTS.md、SOUL.md、USER.md 等上下文。</p>
  </div>
  <div class="stack-item">
    <h3>Tools / Skills / Plugins</h3>
    <p>工具执行、技能补提示、插件扩展 channel、model、speech、image 等能力。</p>
  </div>
  <div class="stack-item">
    <h3>Nodes / UI</h3>
    <p>Control UI 负责聊天与配置，移动 nodes 提供 Canvas、相机、语音和设备动作。</p>
  </div>
</div>

<p class="caption">Graphite Focus 的表达重点是边界清晰，而不是把所有能力做成同权重清单。</p>

---

<!-- _class: section flow -->
## 消息到执行闭环
<p class="section-intro">从消息进入到结果返回，OpenClaw 的链路强调可路由、可执行、可持久化。</p>

<div class="timeline">
  <div class="step">
    <span class="step-no">1</span>
    <h3>Ingress</h3>
    <p>渠道消息先进入 Gateway，再按用户、绑定关系和 sender 路由到目标 agent。</p>
  </div>
  <div class="step">
    <span class="step-no">2</span>
    <h3>Model</h3>
    <p>Agent 先选 primary model，失败时可按 fallback 顺序切换 provider 或别名模型。</p>
  </div>
  <div class="step">
    <span class="step-no">3</span>
    <h3>Tool Use</h3>
    <p>执行阶段可调用 browser、web_search、exec、canvas、nodes、message 等内置工具。</p>
  </div>
  <div class="step">
    <span class="step-no">4</span>
    <h3>Reply</h3>
    <p>结果回写聊天渠道，同时把 sessions、memory、workspace 内容持久化在 Gateway 主机。</p>
  </div>
</div>

<div class="rail-note">
  <div class="rail">
    <strong>补充机制</strong>
    <p>multi-agent routing 支持隔离不同 workspace、认证与 sessions，让不同助手共存但不互相污染。</p>
  </div>
  <div class="rail">
    <strong>平台边界</strong>
    <p>本地保存 state 与 memory；若接云模型或第三方渠道，相关请求仍会经过对应外部服务。</p>
  </div>
</div>

---

<!-- _class: section value -->
## 核心价值与边界
<p class="section-intro">这套架构的价值在于把“随手可用”与“自主管控”放到同一个平台里，但它不是完全离线神话。</p>

<div class="card-grid two value-grid">
  <div class="card">
    <h3>随处可达</h3>
    <p>一个 Gateway 连接多个聊天入口，助手不必依赖单独的新前端。</p>
  </div>
  <div class="card">
    <h3>可扩展</h3>
    <p>插件可补充 channel、model provider、tools、skills、speech、image generation。</p>
  </div>
  <div class="card">
    <h3>可隔离</h3>
    <p>multi-agent routing 支持按 workspace、认证与 sessions 分离不同 agent。</p>
  </div>
  <div class="card">
    <h3>有边界</h3>
    <p>若接云模型或第三方消息平台，数据仍会发送到对应外部服务。</p>
  </div>
</div>

---

<!-- _class: section summary -->
## 一句话带走
<p class="section-intro">把定位、能力和场景收束成 3 个判断，最后一页只留下最重要的认知框架。</p>

<div class="summary-grid">
  <div class="checklist">
    <div class="check-item">
      <h3>定位</h3>
      <p>OpenClaw 是个人 AI 助手的 Gateway 层，不只是聊天机器人本身。</p>
    </div>
    <div class="check-item">
      <h3>能力</h3>
      <p>它把多通道接入、模型切换、工具调用、节点设备和插件扩展放进同一控制面。</p>
    </div>
    <div class="check-item">
      <h3>场景</h3>
      <p>适合做常驻助手、跨渠道工作流，或需要自控 workspace / memory / sessions 的运行环境。</p>
    </div>
  </div>
  <div class="final-callout">
    <span class="meta-label">Closing</span>
    <p>如果重点是“从任何入口使用自己的 AI 助手”，OpenClaw 的架构很有代表性。</p>
    <p class="foot">Primary sources: docs.openclaw.ai / tools / models / faq</p>
  </div>
</div>
