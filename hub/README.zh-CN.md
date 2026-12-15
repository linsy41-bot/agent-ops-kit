[回到首页](../README.zh-CN.md) · [English](README.md) · [回到第一包 → Super Agent](../super-agent/README.zh-CN.md)

# 🟣 Personal Data Hub ｜ 昨晚明明已经改过这句了

> 「换台电脑，找到我昨天改标题的原因和对应稿件，再继续写。」

我遇到过一次特别容易误判的交接。命令行返回成功，消息也进队了。直到有人打开那个窗口，对方才真正开始干活。

所以现在我把三个问题分开查。

| 我想知道 | 去哪看 | 什么算数 |
|---|---|---|
| 昨天定了什么 | Hub 中枢 | Markdown 副本提供线索，冲突回到项目原件 |
| 这件事该谁接 | Mailbox 信箱 | 每个方向一个目录，发件方只追加自己的信 |
| 对方真的开始了吗 | Channels 通道表 | 对方开始执行并留下匹配的回复 |

## 先在一台电脑模拟

从仓库根目录运行 `python3 hub/demo.py`。它会在临时目录里创建两个本地 Git 仓库，复制一份带假密码的笔记，尝试改写旧信，再发一次本地探针。

```text
Source unchanged · password=[REDACTED]
Existing letter refused
Missing Type → change · display only
delivered
```

看到 delivered，只能证明这次本地回环。换了机器、执行端或版本，都要按真实路线重测。

## 建自己的第一份中枢

下面用本仓库的 panel 文档作样本。示例选择机器代号 a，收件方是 b。最后一行打印目录，方便打开检查。

```sh
workspace=$(mktemp -d)
python3 hub/hub.py --root "$workspace" init a
python3 hub/hub.py --root "$workspace" collect ./panel
python3 hub/hub.py --root "$workspace" worklog helper P docs DONE "collected sample" projects/a
python3 hub/hub.py --root "$workspace" mailbox send b check "Check the sample" --kind read-only
python3 hub/hub.py --root "$workspace" mailbox read b
python3 hub/hub.py --root "$workspace" channels
python3 hub/probe.py python3 hub/probe.py --echo
echo "$workspace"
```

- **看副本**　打开 hub/projects/a，原目录结构还在。采集跳过隐藏目录和符号链接，识别常见密钥模式。旧副本会保留，分享前要人工检查
- **看信件**　刚写的信在 mailbox/a-to-b。read b 读取相反方向，所以第一次空白是正常的。漏写 Type 按 change 处理，命令只展示信件
- **看日志**　hub/agent-work/a/worklog 里的每一行都带时间、执行端、机器、类别、状态、摘要和指针
- **看通道**　把探针的接收命令换成你要验证的入口。接收方要返回 started 为真、匹配的随机串 nonce 和非空 reply。把实测结果记进 channels.md

## 第二台机器怎么接

1. 先审阅两个本地仓库的内容，分别提交到你自己的两个私有 Git 远端。机器代号文件留在两个仓库之外
2. 在第二台机器的空目录里分别克隆为 hub、mailbox，旁边新建纯文本文件 machine，内容写 b
3. 读之前先同步。第二台机器运行 `python3 hub/hub.py --root "$workspace" mailbox read a`，其中 workspace 指向第二台机器的目录
4. 写错信就用新编号发更正。每个项目只指定一个写入方，其他机器通过信箱提出修改。共享资源写入前加锁、比对版本，完成后读回

原工作流用过四台机器和四种执行端。公开版测过本地双克隆、日志追加、收信和回环探针。跨机同步由你配置，定时采集、会话摘要和看门程序没有随包提供。

[Skill](SKILL.md) · [完整英文协议与信件格式](README.md) · [探针源码](probe.py)
