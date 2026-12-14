import hashlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from demo import ANSWERS
from run import HERE, run, encode, Console
from lark import Lark


class Flow(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((HERE / "example.json").read_text())

    def test_rework(self):
        with tempfile.TemporaryDirectory() as tmp, patch("sys.stdin", io.StringIO(ANSWERS)):
            folder = run(self.config, Console(), tmp)
            rows = [json.loads(line) for line in (folder / "authorizations.jsonl").read_text().splitlines()]
            self.assertEqual([r["choice"] for r in rows], ["批准", "打回", "可以"])
            for row in rows:
                self.assertEqual(row["ticket"], folder.name)
                self.assertEqual(row["sha256"], hashlib.sha256(encode(row["card"]).encode()).hexdigest())
            self.assertIn("周六", (folder / "order-2.json").read_text())
            self.assertIn("accepted", (folder / "ledger.jsonl").read_text())

    def test_cancel(self):
        with tempfile.TemporaryDirectory() as tmp, patch("sys.stdin", io.StringIO("task\n取消\n")):
            folder = run(self.config, Console(), tmp)
            self.assertFalse(list(folder.glob("order*")))

    def test_vendor(self):
        self.config["checker"] = self.config["worker"]
        with self.assertRaisesRegex(ValueError, "不同厂商"):
            run(self.config, Console(), None)

    def test_lark(self):
        with patch.dict(os.environ, {k: "fixture" for k in
                        ("LARK_OPEN_ID", "LARK_APP_ID", "LARK_APP_SECRET", "LARK_VERIFICATION_TOKEN")}):
            client = Lark()
        header = dict(token="fixture", app_id="fixture", event_id="a", event_type="im.message.receive_v1")
        event = dict(sender={"sender_id":{"open_id":"fixture"}},
                     message=dict(chat_type="p2p", message_type="text", content='{"text":"hello"}'))
        data = dict(header=header, event=event)
        with self.assertRaises(ValueError):
            client.accept({})
        client.accept(data)
        client.accept(data)
        self.assertEqual(client.receive(), "hello")
        self.assertTrue(client.events.empty())
        card = dict(title="test", body="body", id="fresh", options=["yes"])
        with patch.object(client, "request", side_effect=[
                {"tenant_access_token":"fixture"}, {"data":{"message_id":"message"}},
                {"tenant_access_token":"fixture"}, {}]) as request:
            message = client.send(card)
            for n, (user, key) in enumerate([("other","fresh"), ("fixture","old"), ("fixture","fresh")]):
                header.update(event_type="card.action.trigger", event_id=str(n))
                event = dict(operator={"open_id":user}, context={"open_message_id":message},
                             action={"value":{"id":key,"choice":"yes"}})
                client.accept(dict(header=header, event=event))
            self.assertEqual(client.events.qsize(), 2)
            client.update(message, card, client.wait(message, card))
            self.assertEqual(request.call_args.kwargs["method"], "PATCH")
            self.assertNotIn("button", request.call_args.args[1]["content"])
