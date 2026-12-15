[Agent Ops Kit](../README.zh-CN.md) · [English](README.md) · [安装](../PACKAGING.zh-CN.md) · [Skill](SKILL.md)

## Personal Data Hub

**跨机器共享项目上下文，原件保留一个写入方。** 一个 Git 仓库保存 Markdown 副本，另一个保存请求和回信。只在负责该项目的机器上修改原件。

```sh
python3 hub/demo.py
```

演示在临时工作区运行。核对源文件是否保持原样、示例密码是否已打码、旧信能否被改写。`delivered` 只说明本机回环探针收到了符合要求的答复。跨机通道需要单独验证。

## 两个仓库

```mermaid
flowchart LR
    P[项目原件] -->|采集| H[Markdown 副本]
    H -->|读取| B[机器 B]
    A[机器 A] -->|请求| M[信箱]
    M -->|读取| B
    B -->|回复| A
```

副本与原件冲突时，以项目原件为准。信件需要更正时，另发一封并引用原信编号。类型缺失或有歧义时按变更请求处理。读信只展示内容。

## 创建本地工作区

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
- **看通道**　探针独立于信箱运行。把探针的接收命令换成你要验证的入口。接收方要返回 started 为真、匹配的随机串 nonce 和非空 reply。把实测结果记进 channels.md

## 接入第二台机器

1. 先审阅两个本地仓库的内容，分别提交到你自己的两个私有 Git 远端。机器代号文件留在两个仓库之外
2. 在第二台机器的空目录里分别克隆为 hub、mailbox，旁边新建纯文本文件 machine，内容写 b
3. 读之前先同步。第二台机器运行 `python3 hub/hub.py --root "$workspace" mailbox read a`，其中 workspace 指向第二台机器的目录
4. 写错信就用新编号发更正。每个项目只指定一个写入方，其他机器通过信箱提出修改。共享资源写入前加锁、比对版本，完成后读回

## 为什么要查回执

曾有一条通道只负责入队，直到打开窗口才开始执行。另一条通道在恢复会话时意外开出了分支，原会话没有收到更新。接入时还要核对实际接收的会话，工具升级后重新验证。

采集按相对路径复制，常见模式之外的敏感内容可能漏过。旧副本不会自动删除。每次同步前人工检查待提交的文件。若进程中断后留下 `.writer-lock`，先确认写入方已停止。

原工作流用过四台机器和四种执行端。公开版测过本地双克隆、日志追加、收信和回环探针。跨机同步由你配置，定时采集、会话摘要和看门程序没有随包提供。

[完整协议与信件格式（英文）](PROTOCOL.md) · [采集与信箱命令](hub.py) · [探针](probe.py) · [离线测试](test_hub.py)
