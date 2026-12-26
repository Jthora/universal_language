"""A planted keyer, for the conformance run to catch: the keyer of this folder with every key's scale
block written backwards. Its construction strings are right and its keys are not, so its rows part at
the scale block and agree through structure. It is a fault shipped with the check that catches it."""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("_ul_keys_real", str(Path(__file__).resolve().parents[2] / "ul_keys.py"))
R = importlib.util.module_from_spec(_spec)
sys.modules["_ul_keys_real"] = R
_spec.loader.exec_module(R)


def _moved(k):
    k = dict(k)
    b = k["key"].split("-")
    if len(b) > 3:
        b[3] = b[3][::-1] if b[3] != b[3][::-1] else "V" + b[3][1:]
    k["key"] = "-".join(b)
    return k


def key_of_string(s):
    return _moved(R.key_of_string(s))


def key(F, n=24, unit_size=True):
    return _moved(R.key(F, n, unit_size))


from_reading = R.from_reading
concept_key = R.concept_key
block = R.block
