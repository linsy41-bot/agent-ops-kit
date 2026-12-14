import json
import sys

data = json.load(sys.stdin)
role = sys.argv[1]
task = data["task"]
if role == "lead":
    print("按任务原文起草", task)
elif role == "second":
    print("逐条检查来源与版本", task)
elif role == "worker":
    print(f"第 {data['round']} 轮 · {task} · {data['feedback'] or '初稿'}")
else:
    checks = [(task in data["result"], task), ("轮" in data["result"], data["result"][:6])]
    print(json.dumps([{"question": q, "pass": ok, "evidence": evidence}
                      for q, (ok, evidence) in zip(data["criteria"], checks)]))
