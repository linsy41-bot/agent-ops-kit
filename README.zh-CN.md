[English](README.md) · **简体中文**　/　[试跑](#试跑) · [接入你的 Agent](PACKAGING.zh-CN.md) · [MIT](LICENSE)

![Linsy 的第一套 Agent Ops Kit · 派活、审稿、换台电脑接着干](assets/cover.zh-CN.svg)

我是 **Linsy**，一个爱拆解 AI 工作流的博主。这是我第一次把自己用的工作方法打包开源。

有段时间，我同时开着好几个 AI 窗口。一个写稿，一个查证，一个挑错。听起来我有一支团队。仔细看了一下，**团队里最忙的人是我，岗位是复制粘贴。**

后来我把最烦的三件事各写成了一个 Skill。你遇到哪件，就拿走哪一个。

| 我想少干的活 | 用哪个 | 在仓库根目录试一下 |
|---|---|---|
| 守着几个窗口，来回传话、催进度 | 🟢 [Super Agent · 派活](super-agent/README.zh-CN.md) | `python3 super-agent/demo.py` |
| 追问给了 9 分的 AI，剩下那 1 分到底扣在哪 | 🟠 [Panel · 独立评审](panel/README.zh-CN.md) | `python3 panel/demo.py` |
| 换台电脑，把昨天讲过的背景再讲一遍 | 🟣 [Personal Data Hub · 交接](hub/README.zh-CN.md) | `python3 hub/demo.py` |

## 试跑

有 Python 3.9+ 和 Git 就能跑。三个 demo 都用本地模拟数据，零 API Key，零第三方 Python 依赖。

```sh
git clone https://github.com/linsy41-bot/agent-ops-kit.git
cd agent-ops-kit
python3 super-agent/demo.py
```

第一次跑，留意「打回」之后的那行字。第二轮补上了「周六下午三点」，工单号还是原来那个。想自己按一次批准，运行 `python3 super-agent/run.py`。

---

## 假设我明天要发一期 AI 实测

选题叫《三款 AI 会议助手，谁最会写行动项？》。下面是我会怎么分工。你可以把这三段话改成自己的任务，交给装好对应 Skill 的 Agent。三个包可以单独使用。

### 🟢 01　Super Agent ｜ 我只想在该拍板的时候出现

> 把三份纪要里的行动项拎出来，对照同一份逐字稿。每条给我看负责人、截止日和原话。没说日期的，留空。

我最想看到的那张卡，是它在开工前问我「一个人说了‘我们下周看看’，这算承诺吗？」这个问题没说清，后面三张表做得再工整也没用。

两家各出一版方案，我在卡片上定范围。一家执行，换一家逐项验收。结果卡上能看到证据，也能打回。**我点「可以」只代表验收这份结果。发给别人要再批一次。**

[看两张流程图和卡片规则 →](super-agent/README.zh-CN.md) · [读 Skill](super-agent/SKILL.md)

### 🟠 02　Panel ｜ 请给这篇稿子开一张扣分单

> 把同一版稿子交给三家独立评审。每扣半分，都写清楚哪一句、为什么、怎么改。先别让它们看彼此的意见。

比如我写了「A 最准」。一个有用的评审，会让我把这句话改到能核实的程度。

| 稿子里的话 | 扣分理由 | 下一步 |
|---|---|---|
| A 最准 | 表里只统计了找回多少条，没算凭空编了多少条 | 加一列误报数，或把标题收窄到「谁漏得最少」 |

这是示例。真正跑 demo 时，我故意让第三位评审少读最后一节。你会看到它被退回重读。**连稿子都没读完，打几分都不该进汇总。**

[看评审怎么被拦下 →](panel/README.zh-CN.md) · [看两套评分标准](panel/rubrics.md)

### 🟣 03　Personal Data Hub ｜ 第二天，换台电脑接着干

> 昨晚我把「最准」改成了「漏得最少」。请找到这次决定和对应稿件版本，再给我三个标题。

如果新窗口只记得旧标题，它会很勤快地把我昨天删掉的结论写回来。

所以我把「已经定了什么」留在可查的 Markdown 副本里，把「接下来请谁做什么」放进信箱。每个项目只有一个写入方。信件写错就追加更正，前一封留着，后来的人看得懂为什么改。

[看两台机器怎么交接 →](hub/README.zh-CN.md) · [看送达探针](hub/probe.py)

---

## 现在跑到哪一步了

我的日常工作流和你下载的公开版有些差距。这里按你今天能复现的结果来写。

| 包 | 在本机能复现 | 还需要你接什么 |
|---|---|---|
| Super Agent | 终端审批、两份方案、换家验收、打回、授权记录 | [飞书 / Lark 适配器](super-agent/lark.py)只做过模拟测试。真实机器人和模型命令行未联调，自动外发未实现 |
| Panel | 三路并行、扣分账校验、漏读拦截、汇总骨架 | 真实评审命令和专用用户目录需要自己配置。最终改稿清单由召集人核对填写 |
| Hub | 两个本地 Git 仓库、Markdown 脱敏、信箱、日志和回执探针 | 跨机同步需配置 Git 远端，定时采集未实现 |

如果你日常只在一个聊天窗口问几句话，直接用原来的工具更省事。如果你也开始替几个 AI 传话，先试第一包。

## 怎么装，怎么找我

- **只想装一个**　挑一个完整目录交给你的 Agent。也可以把三个 Skill 一起作为 Claude Code 本地插件加载。[接入指南](PACKAGING.zh-CN.md)
- **想看实测过程**　每个包都留了我踩过的坑。比如命令行显示成功，手机上一张卡也没收到。[从这条开始](super-agent/README.zh-CN.md#踩过的坑)
- **有一个比我更折腾的工作流？**　[来 Issues 讲讲](https://github.com/linsy41-bot/agent-ops-kit/issues)。我最想知道你在哪一步还得亲自复制粘贴。用虚构例子就够了

## 致谢

Super Agent 参考了 [DeepSeek 的公开设计与原型](https://github.com/deepseek-ai/dsh-superagent-prototype) 和 [Agent Autoloop 内核](https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md)。这个工具集的介绍方式受到 [Khazix Skills](https://github.com/KKKKhazix/khazix-skills) 启发。

**Linsy** · [Agent Ops Kit](https://github.com/linsy41-bot/agent-ops-kit) · [MIT](LICENSE)
