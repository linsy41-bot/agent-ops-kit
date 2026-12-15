[Agent Ops Kit](README.zh-CN.md) · [English](EXAMPLES.md) · [安装](PACKAGING.zh-CN.md)

## 一张工单，两轮派活

默认执行脚本只回显指令，这个例子验证修改意见如何进入下一轮。使用支持 UTF-8 的 POSIX shell，在仓库根目录完整运行以下命令。示例只用本机模拟数据，文件写入新建的临时目录。

```sh
work=$(mktemp -d) && python3 super-agent/run.py --output "$work" <<'INPUT'
起草周末读书会通知
批准
打回
补上周六下午三点
可以
INPUT
python3 - "$work" <<'PYTHON'
from pathlib import Path
import hashlib, json, sys

ticket, = Path(sys.argv[1]).iterdir()
rows = [json.loads(line) for line in (ticket / "authorizations.jsonl").read_text().splitlines()]
assert [r["choice"] for r in rows] == ["批准", "打回", "可以"]
for r in rows:
    card = json.dumps(r["card"], ensure_ascii=False, sort_keys=True).encode()
    assert r["ticket"] == r["card"]["ticket"] == ticket.name
    assert hashlib.sha256(card).hexdigest() == r["sha256"]
order = json.loads((ticket / "order-2.json").read_text())
assert order["feedback"] == "补上周六下午三点"
print("1 ticket / 2 rounds / 3 verified card digests")
PYTHON
```

末行应为 `1 ticket / 2 rounds / 3 verified card digests`。打开 `$work` 可查两轮派活单。摘要能验证卡片与所存哈希是否一致。能同时改写两者的人仍可篡改记录，因此要限制目录访问。

## 版本说明

**手动交接示例。** 新功能支持导出 CSV，发布说明却写着「支持导出 Excel」。从起草到交接，有三次机会发现或纠正这个偏差。

| 步骤 | 输入 | 判断和记录 |
|---|---|---|
| [Super Agent](super-agent/README.zh-CN.md) | 「起草版本说明，只写有测试通过的格式。」 | 批准范围后，执行方写了「导出 Excel」，验收方给出的证据却是 CSV 测试。打回并要求写明格式。 |
| [Panel](panel/README.zh-CN.md) | 冻结修订后的 Markdown 和功能描述的评分标准。 | 评审指出正文已改，标题仍写 Excel，扣 1 分。编辑核对原文后，将标题改成「将表格导出为 CSV」。 |
| [Hub](hub/README.zh-CN.md) | 将最终决定写回项目，只采集可分享的说明。 | 发出只读请求，请另一台机器回复格式和版本。回信能对应上本次请求，再记为交接完成。 |

操作者决定每步交给下一方的内容。三个包没有统一调度器，不会自动发布。真实写作需要接入自己的 Agent。不要把原始授权日志直接当共享材料。

## 设计取舍

- **授权有范围。** 工单被打回后，最值得保留的是导致返工的那句话。两轮派活单并存，后来的人才有依据解释变更。[派活单模板](super-agent/templates.md)
- **扣分要能还原。** 得分 8.5，扣分就要合计 1.5。即使账平了，评审仍可能引错原文。采纳前应回到冻结版本核对。[回执格式](panel/brief.md)
- **接手要有回音。** 曾有一条通道成功入队后，直到有人打开窗口才执行。每次使用新的随机串，可以识别旧回执。[探针协议](hub/probe.py)

## 验证

在干净的仓库副本里运行。测试使用本机模拟数据，无需模型账号。

```sh
python3 -m unittest discover -s super-agent
python3 -m unittest discover -s panel
python3 -m unittest discover -s hub
```

| 检查 | 预期行为 |
|---|---|
| [Super Agent](super-agent/test_flow.py) | 取消后不生成派活单。执行和验收配置成同一家时拒绝开工。检查模拟回调及卡片摘要。 |
| [Panel](panel/test_review.py) | 模拟截断触发重跑。评审工作目录位于 Git 仓库之外。 |
| [Hub](hub/test_hub.py) | 第二个本地克隆可以读信。只回复已入队，探针判为未确认。 |

实际部署时，按所用工具分别验证真实聊天回调、专用用户目录隔离或远端回执。真实任务数据和凭据留在仓库外。
