[Agent Ops Kit](../README.zh-CN.md) · [English](README.md) · [安装](../PACKAGING.zh-CN.md) · [Skill](SKILL.md)

## Super Agent

**开工前审批范围，交付时逐条验收。** 一张工单对应一个任务。主控与第二家分别出方案，用户在卡片上批准后才派活。执行和验收分属不同厂商。可以从终端操作，也可以接入飞书或 Lark 参考适配器。

```sh
python3 super-agent/demo.py
```

演示中，读书会通知通过了两项检查，却缺少时间。原因在验收题里，程序只检查了任务原文和轮次。如果活动时间决定通知能否使用，就应当把它写进验收题。

## 卡片操作

运行 `python3 super-agent/run.py`，输入任务，按提示选择。

| 卡片 | 选择 | 结果 |
|---|---|---|
| 要你定 | 批准 / 取消 | 批准才生成第一份派活单，取消则停止 |
| 结果卡 | 打回 | 输入修改意见，同一工单进入下一轮 |
| 检查均通过 | 可以 | 接受本地结果 |
| 有检查未通过 | 取消 | 结束任务，也可以选择打回继续修改 |

[核对授权记录](../EXAMPLES.zh-CN.md#一张工单两轮派活) · [卡片与派活单模板](templates.md)

## 单张工单的执行流程

```mermaid
sequenceDiagram
    actor U as 用户
    participant R as 控制程序
    participant W as 执行方
    participant C as 验收方
    U->>R: 聊天或终端输入任务
    Note over R: 两家并行提出方案
    R->>U: 两份方案和验收题
    U->>R: 批准
    loop 同一张工单逐轮处理
        R->>W: 派活单和修改意见
        W-->>R: 交付结果
        R->>C: 任务原文、结果和验收题
        C-->>R: 逐项结论与证据
        R->>U: 结果卡
        U->>R: 通过可接受，未过可取消，均可打回
    end
```

## 外发单独授权

程序在用户接受结果后结束。下图是接入外发系统时的操作要求，当前版本不执行发送。

```mermaid
flowchart LR
    A[已接受的结果] --> B[预览身份、收件人、正文和权限变化]
    B --> C{本人授权}
    C -->|否| D[暂停]
    C -->|是| E[按范围发送并核对回执]
```

## 三条操作规则

1. 从哪里发起任务，就回到哪里确认决定。真实聊天通道需要另查卡片是否送达。
2. 开工前集中确认影响范围的问题。每次批准只覆盖卡片列出的动作。
3. 两家分别出方案，执行与验收也要分属两家。程序检查配置里的厂商名，实际身份由接入方核实。

## 接入自己的命令

把[配置样例](example.json)复制到仓库外的私人目录。替换四个角色的厂商名和命令数组，使用可信命令的绝对路径。运行 `python3 super-agent/run.py --config config.json`，把文件名换成实际路径。每条命令从标准输入读一个 JSON 值，向标准输出返回结果。

| 角色 | 收到 | 返回 |
|---|---|---|
| `lead`、`second` | 各自角色和任务原文 | 各一份方案 |
| `worker` | 两份方案、派活单、验收题、修改意见 | 交付文本 |
| `checker` | 任务原文、结果和验收题 | 按原顺序返回 JSON 数组，逐项包含 `question`、布尔值 `pass` 和非空 `evidence` |

参考[模拟命令](fake.py)。用 `--output` 指定已有的私人目录，默认新建临时目录。每张工单包含逐轮派活单 `order-N.json`、事件台账 `ledger.jsonl` 和授权记录 `authorizations.jsonl`。

## 接飞书或 Lark

机器人要能接收单聊文字、发卡片、收按钮回调、原地更新卡片。使用带机器人能力的自建应用，由运行环境提供 `LARK_APP_ID`、`LARK_APP_SECRET`、`LARK_VERIFICATION_TOKEN` 和目标用户的 `LARK_OPEN_ID`。国际版设置 `LARK_REGION=global`。

把 HTTPS 回调转到本机回环地址的 8765 端口，可用 `LARK_PORT` 改端口。运行 `python3 super-agent/run.py --adapter lark --config config.json`，在运行期间配置事件和卡片回调。选择带验证令牌的明文 JSON v2，订阅 `im.message.receive_v1` 和 `card.action.trigger`。适配器不支持加密事件体。打回后通过单聊补充修改意见。

原工作流在一个聊天平台上用了约一个月，部分环节仍靠手动。公开版只验证了终端流程和模拟回调。一次前台进程处理一单，重启恢复、可靠送达回查、自动提醒和外发尚未实现。

[Send messages](https://open.feishu.cn/document/server-docs/im-v1/message/create) · [Update cards](https://open.feishu.cn/document/server-docs/im-v1/message-card/patch) · [Card callbacks](https://open.feishu.cn/document/feishu-cards/card-callback-communication/card-interaction-scene)

## 为什么要回查送达

曾有一张卡片因为选项过多，命令行返回成功，手机却没有收到。另一次，批量关闭旧卡片触发了重复通知。部署时应限制选项、原地更新并回查送达。只通知的卡片不放授权按钮，未收到答复不能推定批准。

[完整卡片规则与操作笔记（英文）](PROTOCOL.md) · [离线测试](test_flow.py)
