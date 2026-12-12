#!/usr/bin/env python
"""Minimal authenticated obs-websocket v5 client.

No args  -> print a status summary (version, profile, collection, video settings,
            special audio inputs, record status, current scenes).
With args -> `python obsws.py <RequestType> ['<json requestData>']`

Requires `websockets` (>=12, sync client). The password is read from OBS's own
plugin config, so nothing secret lives in this file.
"""
import base64
import hashlib
import json
import os
import sys

URL = "ws://127.0.0.1:4455"


def _password():
    cfg = os.path.join(os.environ.get("APPDATA", ""), "obs-studio", "plugin_config",
                       "obs-websocket", "config.json")
    from pathlib import Path
    path = Path(cfg)
    if not path.exists():
        raise SystemExit("obs-websocket config not found: %s" % cfg)
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not data.get("server_enabled"):
        raise SystemExit("websocket server is disabled: set server_enabled=true in %s" % cfg)
    return data.get("server_password") or "", data.get("server_port", 4455)


def _auth(password, salt, challenge):
    secret = base64.b64encode(hashlib.sha256((password + salt).encode()).digest()).decode()
    return base64.b64encode(hashlib.sha256((secret + challenge).encode()).digest()).decode()


class Client:
    def __init__(self, url=None):
        from websockets.sync.client import connect
        password, port = _password()
        self.ws = connect(url or ("ws://127.0.0.1:%d" % port), max_size=None, open_timeout=10)
        hello = json.loads(self.ws.recv())
        ident = {"rpcVersion": 1, "eventSubscriptions": 0}
        auth = hello.get("d", {}).get("authentication")
        if auth:
            ident["authentication"] = _auth(password, auth["salt"], auth["challenge"])
        self.ws.send(json.dumps({"op": 1, "d": ident}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("op") == 2:
                break
            if msg.get("op") == 9:
                raise SystemExit("websocket auth failed: %s" % msg)
        self._n = 0

    def call(self, request_type, request_data=None):
        self._n += 1
        rid = str(self._n)
        self.ws.send(json.dumps({"op": 6, "d": {"requestType": request_type,
                                                 "requestId": rid,
                                                 "requestData": request_data or {}}}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("op") == 7 and msg["d"].get("requestId") == rid:
                return msg["d"]

    def ok(self, request_type, request_data=None):
        res = self.call(request_type, request_data)
        status = res.get("requestStatus", {})
        if not status.get("result"):
            raise RuntimeError("%s failed: %s" % (request_type, status))
        return res.get("responseData", {})

    def close(self):
        try:
            self.ws.close()
        except Exception:
            pass


def status():
    c = Client()
    v = c.ok("GetVersion")
    print("OBS %s | websocket %s" % (v["obsVersion"], v["obsWebSocketVersion"]))
    print("profile:", c.ok("GetProfileList")["currentProfileName"],
          "| collection:", c.ok("GetSceneCollectionList")["currentSceneCollectionName"])
    print("video:", json.dumps(c.ok("GetVideoSettings")))
    print("special audio inputs:", c.ok("GetSpecialInputs"))
    print("record dir:", c.ok("GetRecordDirectory").get("recordDirectory"))
    print("record status:", c.ok("GetRecordStatus")["outputActive"])
    for key, section in [("RecEncoder", "AdvOut"), ("RecFormat2", "AdvOut"),
                         ("RecFilePath", "AdvOut"), ("RecTracks", "AdvOut"),
                         ("TrackIndex", "AdvOut"), ("Mode", "Output")]:
        try:
            val = c.ok("GetProfileParameter", {"parameterCategory": section,
                                              "parameterName": key}).get("parameterValue")
        except RuntimeError:
            val = None
        print("  %-12s = %s" % (key, val))
    for scene in c.ok("GetSceneList")["scenes"]:
        items = c.ok("GetSceneItemList", {"sceneName": scene["sceneName"]}).get("sceneItems", [])
        print("scene %-18s %s" % (scene["sceneName"],
                                  [(i["sourceName"], "on" if i["sceneItemEnabled"] else "off") for i in items]))
    c.close()


if __name__ == "__main__":
    if len(sys.argv) == 1:
        status()
    else:
        req = sys.argv[1]
        data = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
        cli = Client()
        print(json.dumps(cli.call(req, data), indent=2, ensure_ascii=False))
        cli.close()
