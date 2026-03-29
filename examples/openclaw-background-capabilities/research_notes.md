# Research Notes

- search_mode: required
- topic: OpenClaw 背景与核心能力概览
- checked_on: 2026-03-29
- source_preference: 官方文档 `docs.openclaw.ai` 与官方仓库 `github.com/openclaw/openclaw`

## Search Log

### 1. 产品定位与背景
- Query: `site:docs.openclaw.ai "What is OpenClaw" self-hosted gateway`
- Sources:
  - https://docs.openclaw.ai/
  - https://github.com/openclaw/openclaw
- Adopted: OpenClaw 官方定位是 self-hosted gateway，用一个 Gateway 连接 WhatsApp、Telegram、Discord、iMessage 等聊天渠道到 AI agent；核心差异点是 self-hosted、multi-channel、agent-native、open source。背景页会围绕“个人 AI 助手要随处可达，但控制权与数据边界仍在自己手里”来组织。
- Ignored: 不采用 “The lobster way” 这类口号式表达；不写未验证的用户规模、性能指标或商业化数据。

### 2. 能力分层与扩展方式
- Query: `site:docs.openclaw.ai/tools OpenClaw tools skills plugins`
- Sources:
  - https://docs.openclaw.ai/tools
- Adopted: 能力页采用三层结构来表达。Tools 是 agent 调用的 typed functions；Skills 是注入系统提示的 `SKILL.md`；Plugins 负责打包 channel、model provider、tool、skill、speech、image generation 等扩展。Built-in tools 可概括为 exec、browser、web search、file I/O、apply_patch、message、canvas、nodes、cron、image、sub-agents。
- Ignored: 不把工具列表逐项铺满一页；只保留最能体现平台边界和“agent-native”特征的代表能力。

### 3. 核心流程、节点与运行机制
- Query: `site:docs.openclaw.ai OpenClaw nodes gateway multi-agent routing memory`
- Sources:
  - https://docs.openclaw.ai/concepts/features
  - https://docs.openclaw.ai/concepts/models
  - https://docs.openclaw.ai/help/faq
  - https://docs.openclaw.ai/concepts/multi-agent
- Adopted: 流程页可画成 `Channels / Apps -> Gateway -> Agent Runtime -> Tools / Plugins / Model Providers -> Nodes / UI -> Reply`。补充能力点包括 isolated sessions、多模型 primary + fallback、iOS / Android nodes、Web Control UI、memory 以 Markdown 文件持久化。价值表达里要保留一个边界说明：本地保存的是 state / sessions / memory / workspace，但调用外部模型和聊天平台时仍会经过对应服务。
- Ignored: 不把端口、token、Raspberry Pi 资源要求等运维细节放进主线；也不夸大成“完全离线”或“零外部依赖”。
