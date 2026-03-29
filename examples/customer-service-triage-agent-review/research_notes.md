# Research Notes

- search_mode: required
- Focus: 补强“客服分诊 Agent”的流程拆解和执行模块边界，不引入无法验证的厂商 ROI。

## Search Log

- Query: customer service ticket triage workflow routing classification priority official guide
- Adopted: 参考 Zendesk 对智能分诊的拆法，将入口识别能力定义为“意图、语言、情绪”三类信号，并把执行动作拆成“转自助、补资料、路由到对应队列、转外部系统”四类；这会直接体现在方案页和流程页，避免把“分类”讲成单一派单动作。
- Ignored: 未采用 Zendesk 文中偏产品功能介绍的表述，也不引用任何关于时效提升或成本下降的营销式数字。
- Source: Zendesk, Intelligent triage use cases and workflows, https://support.zendesk.com/hc/en-us/articles/5222280338202-Intelligent-triage-use-cases-and-workflows

- Query: skill-based routing customer service priority queue official documentation
- Adopted: 参考 Amazon Connect 的 queue-based routing 说明，把执行层设计成“分诊结果 -> 队列/路由画像 -> 技能匹配 -> 优先级与延迟策略 -> 人工接管”，强调一个请求可以映射多个队列和多个路由画像，便于表达 SLA、兜底队列和升级路径。
- Ignored: 未采用过于平台绑定的后台配置细节，也不把电话呼叫中心术语原样搬进全渠道客服方案。
- Source: Amazon Connect, Queue-based routing to route customers to a specific contact center agent, https://docs.aws.amazon.com/connect/latest/adminguide/concepts-queue-based-routing.html
