"""Local Markdown mirror and append-only mailbox for one machine."""
import argparse
from datetime import datetime
import os
from pathlib import Path
import re
import subprocess
import tempfile
import uuid


def label(value):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", value) or "-to-" in value:
        raise ValueError("invalid machine or agent label")
    return value


def redact(text):
    text = re.sub(r"(?s)-----BEGIN [^-]*PRIVATE KEY-----.*?(?:-----END [^-]*PRIVATE KEY-----|\Z)",
                  "[REDACTED]", text)
    text = re.sub(r'''(?im)(["']?[\w.-]*(?:password|passwd|secret|token|api[-_]?key|access[-_]?key|authorization)["']?\s*[:=]\s*)(?:"[^"]*"|'[^']*'|[^\r\n]+)''',
                  r"\1[REDACTED]", text)
    return re.sub(r"(?i)\b(?:bearer\s+\S+|(?:gh[pousr]_|github_pat_|sk-|xox[baprs]-|AKIA)[A-Za-z0-9_-]{8,})",
                  "[REDACTED]", text)


def safe(root, *parts):
    p = root
    for part in parts:
        if part in {"", ".", ".."} or Path(part).name != part:
            raise ValueError("invalid component")
        p = p / part
        if p.is_symlink() or (p.is_file() and p.stat().st_nlink > 1):
            raise ValueError("symlink in destination")
    return p


def init(root, machine):
    label(machine)
    root.mkdir(parents=True, exist_ok=True)
    if any(root.iterdir()):
        raise ValueError("choose an empty directory")
    for name, description in [("hub", "Derived Markdown mirror. Edit the source project."),
                              ("mailbox", "Each sender writes its own direction. Append corrections.")]:
        repo = root / name
        subprocess.run(["git", "init", "-q", str(repo)], check=True)
        (repo / "README.md").write_text("## " + name + "\n\n" + description + "\n")
    (root / "hub/projects" / machine).mkdir(parents=True)
    (root / "hub/agent-work" / machine / "worklog").mkdir(parents=True)
    (root / "machine").write_text(machine)


def collect(root, machine, source):
    source = source.resolve(strict=True)
    if not source.is_dir() or root == source or root in source.parents or source in root.parents:
        raise ValueError("source must be a separate directory")
    count = 0
    for directory, dirs, names in os.walk(source):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for name in sorted(names):
            src = Path(directory) / name
            if src.is_symlink() or not src.is_file() or src.suffix.lower() != ".md":
                continue
            target = safe(root, "hub", "projects", machine, *src.relative_to(source).parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            content = redact(src.read_text(encoding="utf-8"))
            with tempfile.NamedTemporaryFile("w", dir=target.parent, delete=False, encoding="utf-8") as tmp:
                tmp.write(content)
            os.replace(tmp.name, target)
            count += 1
    print("Markdown files:", count)


def worklog(root, machine, args):
    fields = [datetime.now().strftime("%Y-%m-%d %H:%M:%S"), label(args.agent) + "@" + machine,
              args.scope, args.category, args.state, args.note, args.pointer]
    if any(not f.strip() or "|" in f or len(f.splitlines()) != 1 or "\n" in f or "\r" in f for f in fields):
        raise ValueError("one line per entry")
    path = safe(root, "hub", "agent-work", machine, "worklog", args.agent + ".md")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as log:
        log.write(" | ".join(map(redact, fields)) + "\n")
    print(path)


def mailbox(root, machine, args):
    peer = label(args.peer)
    if peer == machine:
        raise ValueError("choose a different peer")
    sending = args.action == "send"
    sender, recipient = (machine, peer) if sending else (peer, machine)
    directory = safe(root, "mailbox", sender + "-to-" + recipient)
    if sending:
        now = datetime.now()
        letter = args.letter or now.strftime("MB-%Y%m%d-") + uuid.uuid4().hex[:8]
        if not re.fullmatch(r"MB-\d{8}-[A-Za-z0-9]+", letter):
            raise ValueError("invalid letter id")
        directory.mkdir(exist_ok=True)
        if list(directory.glob(f"*_{letter}_*.md")):
            raise FileExistsError("existing letter is immutable")
        name = now.strftime("%Y%m%d-%H%M_") + letter + "_" + label(args.subject) + ".md"
        path = safe(directory, name)
        header = (f"Type: {args.kind}\nFrom: {label(args.agent)}@{machine}\n"
                  f"To: {peer}\nLetter: {letter}\n\n")
        with path.open("x", encoding="utf-8") as stream:
            stream.write(header + redact(args.body) + "\n")
        print(name)
    else:
        for path in sorted(directory.glob("*.md")):
            text = safe(directory, path.name).read_text(encoding="utf-8")
            types = re.findall(r"(?im)^Type:([^\n]*)", text.split("\n\n", 1)[0])
            kind = "read-only" if [x.strip() for x in types] == ["read-only"] else "change"
            print(path.name, "[" + kind + " · display only]", "\n" + text)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    sub = parser.add_subparsers(dest="op", required=True)
    sub.add_parser("init").add_argument("machine")
    sub.add_parser("collect").add_argument("source", type=Path)
    sub.add_parser("channels")
    log = sub.add_parser("worklog")
    log.add_argument("agent")
    log.add_argument("scope", choices=["P","W"])
    for key in ("category", "state", "note", "pointer"):
        log.add_argument(key)
    box = sub.add_parser("mailbox").add_subparsers(dest="action", required=True)
    send = box.add_parser("send")
    send.add_argument("peer")
    send.add_argument("subject")
    send.add_argument("body")
    send.add_argument("--letter")
    send.add_argument("--agent", default="agent")
    send.add_argument("--kind", choices=["change","read-only"], default="change")
    box.add_parser("read").add_argument("peer")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.op == "init":
        init(root, args.machine)
        return
    machine = label(safe(root, "machine").read_text().strip())
    if args.op == "mailbox" and args.action == "read":
        mailbox(root, machine, args)
        return
    lock = root / ".writer-lock"
    lock.mkdir()
    try:
        if args.op == "collect":
            collect(root, machine, args.source)
        elif args.op == "worklog":
            worklog(root, machine, args)
        elif args.op == "mailbox":
            mailbox(root, machine, args)
        else:
            path = safe(root, "hub", "projects", machine, "channels.md")
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("x") as stream:
                stream.write("| To | Route | Started | Reply | Evidence |\n|---|---|---|---|---|\n")
            print(path)
    finally:
        lock.rmdir()


if __name__ == "__main__":
    os.umask(0o077)
    try:
        main()
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc))
