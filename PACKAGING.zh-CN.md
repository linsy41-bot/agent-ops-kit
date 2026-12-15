[Agent Ops Kit](README.zh-CN.md) · [English](PACKAGING.md) · [示例](EXAMPLES.zh-CN.md)

## 安装与接入

| 用途 | 需要什么 | 如何验证 |
|---|---|---|
| 先看运行结果 | Git 和 Python 3.9+ | 在仓库根目录运行一个[离线示例](README.zh-CN.md#快速开始) |
| 在项目中使用一个 Skill | 将整个包复制到项目的 Skills 目录 | 在新会话里找到对应 Skill 和配套脚本 |
| 在 Claude Code 加载三个 Skill | 保留完整仓库和插件清单 | 在技能列表中核对三项 |
| 工具只读取 AGENTS.md | 选取所需的规则片段 | 检查片段指向正确的本地文件 |

> Skill 描述工作方法，脚本负责执行。加载 Skill 不会自动配置服务、授予写入权限或外发消息。

## Codex 项目安装

在工具集根目录运行。将第一行改为已有项目的路径。可选目录为 `super-agent`、`panel`、`hub`。目标目录重名时，命令会在复制前停止。

```sh
project="$HOME/example-project"
skill=super-agent
dest="$project/.agents/skills"
test -d "$project" && mkdir -p "$dest" && mkdir "$dest/$skill" && cp -R "$skill/." "$dest/$skill/"
```

在目标项目里新开会话，输入 `$super-agent`。只复制 SKILL.md 会漏掉脚本和模板。[Codex 官方说明](https://learn.chatgpt.com/docs/build-skills)

## Claude Code 本地插件

在本仓库根目录运行以下命令。第一行检查清单，第二行为这次会话加载本地插件。打开技能列表，检查 super-agent、panel、hub 是否都在。

```sh
claude plugin validate .
claude --plugin-dir .
```

[插件加载说明](https://code.claude.com/docs/en/plugins/overview) · [清单格式](https://code.claude.com/docs/en/plugins/manifest-reference)

## AGENTS.md 规则片段

取 [AGENTS 片段](AGENTS.fragment.md) 里需要的一节，合并进已有规则，把链接改成你本地的实际位置。[AGENTS.md 官方说明](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

## 使用真实输入

- [Super Agent](super-agent/README.zh-CN.md) 配置四个角色的命令并改写验收题，试聊天卡片时另配机器人
- [Panel](panel/README.zh-CN.md) 准备定稿、填好的题面、评分标准和三家评审命令
- [Hub](hub/README.zh-CN.md) 先选一个空目录和一个适合共享的 Markdown 目录，再配置自己的私有远端

离线 demo 在干净克隆里跑过。实际插件加载、模型账号和机器人回调需要在你的环境验证。私人任务、回执和凭据保存在公开仓库之外。

## 常见问题

- **找不到脚本。** 检查当前目录。以上安装步骤从工具集根目录执行。单独复制了包后，进入包目录再运行 `python3 demo.py`。
- **主控或验收厂商冲突。** 检查实际提供商和配置。两位规划者需要不同厂商，执行者与验收者也需要不同厂商。
- **Hub 拒绝采集。** 确保工作区与源目录互不包含，并指定单独的空工作区用于初始化。
