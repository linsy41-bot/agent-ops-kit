"""One foreground ticket. Put a TLS reverse proxy in front of the loopback listener."""
import hmac
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from queue import Queue
from threading import Thread
from urllib.request import Request, urlopen


def render(card, decision=None):
    elements = [{"tag": "div", "text": {"tag": "plain_text", "content": card["body"]}}]
    if not decision:
        elements.append({"tag": "action", "actions": [
            {"tag": "button", "text": {"tag": "plain_text", "content": option},
             "value": {"id": card["id"], "choice": option}} for option in card["options"]]})
    title = card["title"] + (" · " + decision if decision else "")
    return json.dumps({"config": {"update_multi": True},
                       "header": {"title": {"tag": "plain_text", "content": title}},
                       "elements": elements}, ensure_ascii=False)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        self.connection.settimeout(5)
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 1048576:
                raise ValueError
            reply = self.server.client.accept(json.loads(self.rfile.read(length)))
        except (ValueError, TypeError, KeyError, AttributeError, OSError):
            self.send_error(400)
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(reply).encode())


class Lark:
    def __init__(self):
        self.user = os.environ["LARK_OPEN_ID"]
        self.verification = os.environ["LARK_VERIFICATION_TOKEN"]
        self.app = os.environ["LARK_APP_ID"]
        self.secret = os.environ["LARK_APP_SECRET"]
        if not all([self.user, self.verification, self.app, self.secret]):
            raise ValueError("missing app configuration")
        self.base = ("https://open.larksuite.com" if os.getenv("LARK_REGION") == "global"
                     else "https://open.feishu.cn") + "/open-apis"
        self.events = Queue()
        self.seen = set()

    def __enter__(self):
        self.server = HTTPServer(("127.0.0.1", int(os.getenv("LARK_PORT", "8765"))), Handler)
        self.server.client = self
        Thread(target=self.server.serve_forever, daemon=True).start()
        return self

    def __exit__(self, *args):
        self.server.shutdown()
        self.server.server_close()

    def accept(self, data):
        header = data.get("header", data)
        if not hmac.compare_digest(header.get("token", ""), self.verification):
            raise ValueError("invalid callback")
        if data.get("type") == "url_verification":
            return {"challenge": data["challenge"]}
        if header["app_id"] != self.app or header["event_id"] in self.seen:
            return {}
        event = data["event"]
        if header["event_type"] == "im.message.receive_v1":
            msg = event["message"]
            if (event["sender"]["sender_id"]["open_id"] == self.user and
                    msg["chat_type"] == "p2p" and msg["message_type"] == "text"):
                self.events.put(("text", json.loads(msg["content"])["text"]))
        elif header["event_type"] == "card.action.trigger":
            if event["operator"]["open_id"] == self.user:
                value = event["action"]["value"]
                self.events.put(("button", event["context"]["open_message_id"],
                                 value["id"], value["choice"]))
        self.seen.add(header["event_id"])
        return {}

    def request(self, path, body, method="POST", token=None):
        headers = {"Content-Type": "application/json"}
        if token:
            headers["Authorization"] = "Bearer " + token
        req = Request(self.base + path, json.dumps(body).encode(), headers, method=method)
        with urlopen(req, timeout=15) as response:
            result = json.load(response)
        if result.get("code") != 0:
            raise RuntimeError("Lark API request failed")
        return result

    def token(self):
        return self.request("/auth/v3/tenant_access_token/internal",
                            {"app_id": self.app, "app_secret": self.secret})["tenant_access_token"]

    def send(self, card):
        result = self.request("/im/v1/messages?receive_id_type=open_id",
                              {"receive_id": self.user, "msg_type": "interactive",
                               "content": render(card), "uuid": card["id"]}, token=self.token())
        return result["data"]["message_id"]

    def wait(self, message, card):
        while True:
            event = self.events.get()
            if event[:3] == ("button", message, card["id"]) and event[3] in card["options"]:
                return event[3]

    def receive(self):
        while True:
            event = self.events.get()
            if event[0] == "text":
                return event[1].strip()

    def update(self, message, card, choice):
        self.request("/im/v1/messages/" + message, {"content": render(card, choice)},
                     method="PATCH", token=self.token())
