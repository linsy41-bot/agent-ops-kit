## Super Agent 简化版

[English](README.md)

把任务交给一个 Agent，再请另一家模型按事先约定的标准验收。开工前，你在决策卡上定范围。交付时，你在结果卡上看证据，决定接受还是打回。

首发提供 [Skill](super-agent/SKILL.md)、[两张流程图](super-agent/README.md)和[工单模板](super-agent/templates.md)。可以先用文字走一遍流程。真实收发卡片需要自备消息适配器和 Agent 运行环境。

## 用一张工单试跑

1. 请 Agent 用一页纸比较两个开源库。先在决策卡上定好比较对象、读者和比较维度
2. 写明验收标准。每条兼容性结论都要附对应版本的来源链接
3. 请另一家模型核对同一版比较稿，把缺失的证据标在对应结论旁边
4. 查看结果卡，接受交付或在原工单打回。发给其他人需要另行确认

Codex、Claude Code 和只读 AGENTS.md 的工具可参考[接入说明](PACKAGING.md)。

Super Agent 参考 [DeepSeek 的公开设计与原型](https://github.com/deepseek-ai/dsh-superagent-prototype)和 [Agent Autoloop 内核](https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md)。

## 许可证

MIT。
