[English](README.md) · **简体中文**　 /　 [快速开始](#快速开始) · [安装](PACKAGING.zh-CN.md) · [示例](EXAMPLES.zh-CN.md) · [MIT](LICENSE)

![Agent Ops Kit · 多 Agent 协作中的审批、评审与交接](assets/cover.zh-CN.svg)

**Agent Ops Kit** 是一套用于多 Agent 协作的开源工具。三个 Skill 可以独立使用，分别帮你核对审批范围、评审版本和跨机交接结果。

| 工具 | 能核对什么 | 在仓库根目录运行 |
|---|---|---|
| [Super Agent](super-agent/README.zh-CN.md) | 用审批卡片决定是否派活，打回后沿用原工单。终端可直接试，聊天接入需配置。 | `python3 super-agent/demo.py` |
| [Panel](panel/README.zh-CN.md) | 三家独立评审同一版稿件。末节标题对不上，这份评审就要重跑。 | `python3 panel/demo.py` |
| [Personal Data Hub](hub/README.zh-CN.md) | 跨设备共享脱敏副本。对方启动并回传匹配的答复，才记为送达。 | `python3 hub/demo.py` |

## 快速开始

需要 Python 3.9+ 和 Git。三个演示都使用本地模拟数据，离线运行，无需 API Key 或第三方 Python 包。先跑一张工单。

```sh
git clone https://github.com/linsy41-bot/agent-ops-kit.git
cd agent-ops-kit
python3 super-agent/demo.py
```

![终端实跑节选。批准方案，打回第一稿，接受补上时间的第二稿。](assets/ticket.gif)

**两项验收都通过了，通知却没写时间。** 默认验收题只要求核对任务原文和轮次。操作者在结果卡上点「打回」，补了一句「周六下午三点」。第二轮派活单带上了这条修改意见，工单号保持不变。

运行 `python3 super-agent/run.py` 可以自己做决定。[查看卡片操作](super-agent/README.zh-CN.md#卡片操作) · [核对两轮记录](EXAMPLES.zh-CN.md#一张工单两轮派活)

---

## 三个判断分别需要什么证据

三个工具各自记录一类事实。可以单独使用，也可以由操作者选择要传给下一步的材料。

![三条独立流程。Super Agent 记录审批，Panel 生成汇总模板，Hub 保存副本和信件。](assets/flows.zh-CN.svg)

- **授权记录**　`authorizations.jsonl` 保存卡片全文、SHA-256 摘要和选择。接受结果后，向其他人发送仍需单独授权。
- **评审回执**　`summary.md` 列出版本、回执状态和待填表格。扣分合计与得分相符后，编辑仍需回到原文核实依据。
- **交接记录**　副本与信件分别入库。探针另查启动标记、本次随机串和非空回复。对方响应后，任务还需验收。

[用一份版本说明串起三个工具](EXAMPLES.zh-CN.md#版本说明) · [设计取舍](EXAMPLES.zh-CN.md#设计取舍)

## 选择接入方式

- **本地试跑**　从上表任选一条命令。只在单个对话里处理简单问题时，维护这些记录的成本往往更高。
- **安装 Skill**　复制完整目录，保留脚本与模板。[Codex、Claude Code 和 AGENTS.md 接入指南](PACKAGING.zh-CN.md)
- **接入自己的 Agent**　分别查看 [Super Agent](super-agent/SKILL.md)、[Panel](panel/SKILL.md) 和 [Hub](hub/SKILL.md) 的输入、权限与返回要求。示例使用模拟 Agent。

## 当前能力与边界

| 工具 | 本地可复现 | 接入条件与限制 |
|---|---|---|
| Super Agent | [双方案、审批、打回和逐项验收](super-agent/test_flow.py) | [飞书 / Lark](super-agent/lark.py) 仅测过模拟回调。真实机器人与模型命令尚未联调，未实现自动外发。 |
| Panel | [三路并行、回执校验、汇总模板](panel/test_review.py) | 自备评审命令和专用用户目录，召集人核对后填写汇总表。 |
| Hub | [双仓库、脱敏、工作日志、信箱](hub/test_hub.py)及[本机回环探针](hub/probe.py) | 跨机同步需配置私有 Git 远端。未内置定时采集，来信不会自动执行。 |

[复现测试](EXAMPLES.zh-CN.md#验证) · [提交脱敏后的问题样例](https://github.com/linsy41-bot/agent-ops-kit/issues)

---

## 关于项目

[Linsy](https://github.com/linsy41-bot) 开发和维护这套工具，关注人在多 Agent 协作中如何分配任务、核查结果和保留决策依据。采用 [MIT 许可](LICENSE)。

Super Agent 的设计参考了 [DeepSeek 公开原型](https://github.com/deepseek-ai/dsh-superagent-prototype) 和 [Agent Autoloop](https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md)。三个 Skill 独立分发的形式受到 [Khazix Skills](https://github.com/KKKKhazix/khazix-skills) 启发。
