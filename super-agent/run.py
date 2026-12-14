"""One ticket per invocation. Commands read one JSON value on stdin."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import uuid

HERE = Path(__file__).resolve().parent


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


class Console:
    def receive(self):
        return input("任务 > ").strip()

    def send(self, card):
        print(card["title"], card["body"], sep="\n")
        return card["id"]

    def wait(self, message, card):
        while True:
            answer = input(" / ".join(card["options"]) + " > ").strip()
            if answer in card["options"]:
                return answer

    def update(self, message, card, choice):
        print("已选择", choice)


def validate(config):
    vendors = {}
    for role in ("lead", "second", "worker", "checker"):
        spec = config[role]
        vendors[role] = spec["vendor"].strip().casefold()
        if not vendors[role] or not isinstance(spec["command"], list) or not spec["command"]:
            raise ValueError("vendor and command array required")
    if vendors["worker"] == vendors["checker"]:
        raise ValueError("干活与验收必须来自不同厂商")
    if vendors["lead"] == vendors["second"]:
        raise ValueError("主控与第二方案必须来自不同厂商")


def invoke(config, role, payload, folder):
    spec = config[role]
    args = [sys.executable if arg == "{python}" else arg.replace("{here}", str(HERE))
            for arg in spec["command"]]
    env = {key: value for key, value in os.environ.items()
           if not key.startswith(("LARK_", "FEISHU_"))}
    result = subprocess.run(args, cwd=folder, env=env, text=True, capture_output=True,
                            input=encode(dict(payload, role=role)), timeout=300, check=True)
    if not result.stdout.strip():
        raise ValueError("empty reply from " + role)
    return result.stdout.strip()


def run(config, adapter, parent):
    validate(config)
    task = adapter.receive()
    if not task:
        raise ValueError("empty request")
    ticket = uuid.uuid4().hex
    folder = Path(parent) / ticket
    folder.mkdir(mode=0o700)
    print("Ticket", ticket, folder)
    number = 1

    def log(event, **details):
        entry = dict(time=datetime.now(timezone.utc).isoformat(), ticket=ticket, round=number,
                     event=event, **details)
        name = "authorizations" if event == "choice" else "ledger"
        with (folder / (name + ".jsonl")).open("a") as stream:
            stream.write(encode(entry) + "\n")
            stream.flush()
            os.fsync(stream.fileno())

    def card(title, body, options):
        data = dict(title=title, body=body, id=uuid.uuid4().hex, ticket=ticket,
                    round=number, options=options)
        digest = hashlib.sha256(encode(data).encode()).hexdigest()
        message = adapter.send(data)
        log("waiting", message=message, sha256=digest)
        choice = adapter.wait(message, data)
        if choice not in options:
            raise ValueError("unexpected decision")
        log("choice", card=data, message=message, actor=getattr(adapter, "user", "console"),
            choice=choice, sha256=digest)
        adapter.update(message, data, choice)
        log("decided", message=message, choice=choice)
        return choice

    log("received", task=task)
    criteria = config["criteria"]
    if not isinstance(criteria, list) or not criteria or not all(isinstance(q, str) and q.strip() for q in criteria):
        raise ValueError("provide acceptance questions")
    with ThreadPoolExecutor(2) as pool:
        pending = {}
        for role in ("lead", "second"):
            (folder / role).mkdir()
            pending[role] = pool.submit(invoke, config, role, {"task": task}, folder / role)
        plans = {role: job.result() for role, job in pending.items()}
    body = f"{task}\nA: {plans['lead']}\nB: {plans['second']}\n验收: {encode(criteria)}"
    if card("要你定", body, ["批准", "取消"]) != "批准":
        log("cancelled")
        return folder

    feedback = ""
    while True:
        order = dict(ticket=ticket, task=task, round=number, plans=plans,
                     criteria=criteria, feedback=feedback)
        with (folder / f"order-{number}.json").open("x") as stream:
            stream.write(encode(order))
        log("working")
        result = invoke(config, "worker", order, folder)
        checks = json.loads(invoke(config, "checker", dict(task=task, result=result,
                                                          criteria=criteria), folder))
        if not isinstance(checks, list) or len(checks) != len(criteria):
            raise ValueError("one verdict per question required")
        for q, item in zip(criteria, checks):
            if item["question"] != q or type(item["pass"]) is not bool or not item["evidence"].strip():
                raise ValueError("invalid verdict")
        log("checked", result=result, checks=checks)
        options = ["可以", "打回"] if all(c["pass"] for c in checks) else ["打回", "取消"]
        decision = card(f"结果卡 · 第 {number} 轮", result + "\n" + encode(checks), options)
        if decision != "打回":
            log("accepted" if decision == "可以" else "cancelled")
            return folder
        feedback = adapter.receive()
        log("rework", feedback=feedback)
        number += 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, default=HERE / "example.json")
    parser.add_argument("--adapter", choices=["console", "lark"], default="console")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    config = json.loads(args.config.read_text())
    try:
        validate(config)
        parent = args.output or Path(tempfile.mkdtemp(prefix="tickets-"))
        if args.adapter == "lark":
            from lark import Lark
            with Lark() as client:
                run(config, client, parent)
        else:
            run(config, Console(), parent)
    except (ValueError, KeyError, subprocess.SubprocessError) as error:
        parser.error(str(error))
