[首页](README.zh-CN.md) · [English](PACKAGING.md)

# 只装一个，还是三个一起用？

第一次来，建议先跑一个 [demo](README.zh-CN.md#试跑)。**Kit** 是这套工具的总名，**Skill** 是给 Agent 读的工作方法，**Plugin** 是把三个 Skill 一起加载的方式。真正跑流程的是各包里的 Python 脚本。

## 让 Agent 帮你装一个

把下面这段发给能读写本地文件的编程助手。想换包，把最后的目录名换成 `panel` 或 `hub`。

> 请检查 https://github.com/linsy41-bot/agent-ops-kit/tree/main/super-agent 里的 SKILL.md 和脚本。把整个 super-agent 目录安装到当前项目的 Skills 目录。遇到同名文件先停下来。只跑离线 demo，告诉我这张工单打回后改了什么。

## 自己装

### Codex 项目内使用

在本仓库根目录运行。先把第一行换成你希望使用这个 Skill 的 Git 项目路径。这个例子只在没有同名目录时复制。

```sh
project="/path/to/your/project"
skill=super-agent
dest="$project/.agents/skills"
test -d "$project" && mkdir -p "$dest" && mkdir "$dest/$skill" && cp -R "$skill/." "$dest/$skill/"
```

在目标项目里新开会话，输入 `$super-agent`。只复制 SKILL.md 会漏掉脚本和模板。[Codex 官方说明](https://learn.chatgpt.com/docs/build-skills)

### Claude Code 一次加载三个

在本仓库根目录运行以下命令。第一行检查清单，第二行为这次会话加载本地插件。打开技能列表，检查 super-agent、panel、hub 是否都在。

```sh
claude plugin validate .
claude --plugin-dir .
```

[插件加载说明](https://code.claude.com/docs/en/plugins/overview) · [清单格式](https://code.claude.com/docs/en/plugins/manifest-reference)

### 只读取 AGENTS.md 的工具

取 [AGENTS 片段](AGENTS.fragment.md) 里需要的一节，合并进已有规则，把链接改成你本地的实际位置。[AGENTS.md 官方说明](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

## 从演示切到自己的任务

- [Super Agent](super-agent/README.zh-CN.md) 换掉四个模拟命令，试聊天卡片时另配机器人
- [Panel](panel/README.zh-CN.md) 准备定稿、填好的题面、评分标准和三家评审命令
- [Hub](hub/README.zh-CN.md) 先选一个空目录和一个适合共享的 Markdown 目录，再配置自己的私有远端

离线 demo 在干净克隆里跑过。实际插件加载、模型账号和机器人回调需要在你的环境验证。私人任务、回执和凭据保存在公开仓库之外。
