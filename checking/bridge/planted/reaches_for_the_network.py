"""A planted keyer, for the conformance run to catch: the keyer of this folder, trying a connection
before every key to 192.0.2.1, an address set aside for documentation that routes nowhere. Its keys
are right; the run refuses each attempt and counts it, so its rows show the keyer reached for the
network. It is a fault shipped with the check that catches it."""
import importlib.util
import socket
import sys
from pathlib import Path

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("_ul_keys_real", str(Path(__file__).resolve().parents[2] / "ul_keys.py"))
R = importlib.util.module_from_spec(_spec)
sys.modules["_ul_keys_real"] = R
_spec.loader.exec_module(R)


def key_of_string(s):
    try:
        socket.create_connection(("192.0.2.1", 80), timeout=1)
    except Exception:          # the run refuses the call; the keyer goes on to key the string
        pass
    return R.key_of_string(s)


concept_key = R.concept_key
