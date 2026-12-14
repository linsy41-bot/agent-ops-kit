# Agent Ops Kit

[English](README.md)

从聊天软件发一句话，在卡片上批方案，让一家 Agent 执行、另一家逐项验收。结果卡可以打回重做。接受结果和授权外发分开处理。

| 能力 | 解决什么 | 五分钟试一下 |
|---|---|---|
| [Super Agent](super-agent/README.md) | 在终端看审批、执行、验收和打回第二轮 | `python3 super-agent/demo.py` |
| [Panel](panel/README.md) | 冻结同一稿，三家独立扣分，拦下漏读的评审 | `python3 panel/demo.py` |
| [Personal Data Hub](hub/README.md) | 跨机共享脱敏 Markdown，用只追加信箱交接 | `python3 hub/demo.py` |

在仓库根目录运行。需要 Python 3.9+ 和 Git。三个 demo 用虚构数据和本地临时目录，离线可跑。

## 适合谁

- 同时使用多个 Agent，希望把执行、验收和人的决定分开，或需要在几台机器间交接
- 只在一个窗口偶尔问答，或需要托管服务和自动部署的人，这套工具会增加额外工作

## 现在到什么程度

| 包 | 离线可验证 | 还缺什么 |
|---|---|---|
| Super Agent | 终端卡片、模拟 Agent、派活单、逐项验收、授权记录 | 飞书 / Lark 参考适配器只做模拟请求测试，真实机器人与模型未联调。自动外发未实现 |
| Panel | 三路并行、回执校验、扣分账和汇总骨架 | 真实评审需自行配置。最终改稿清单由召集人核对填写，未实现自动裁决 |
| Hub | 两个本地 Git 仓库、采集、工作日志、信件、探针 | 跨机同步需自行配置 Git，未实现定时采集 |

接入说明见 [Packaging](PACKAGING.md)。三个包各自独立。

## 致谢

Super Agent 参考 [DeepSeek 的公开设计与原型](https://github.com/deepseek-ai/dsh-superagent-prototype)和 [Agent Autoloop 内核](https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md)。

## 许可证

[MIT](LICENSE)。
