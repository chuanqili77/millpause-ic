"""Offline state-machine tests. The prompt boundary is a controlled fixture."""
import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

identity = lambda f: f
vm = SimpleNamespace(UserError=ValueError)
gl = SimpleNamespace(Contract=object, public=SimpleNamespace(view=identity, write=identity),
                     message=SimpleNamespace(sender_address="0x" + "1" * 40),
                     vm=vm, eq_principle=SimpleNamespace(strict_eq=lambda f: f()),
                     nondet=SimpleNamespace())
sys.modules["genlayer"] = SimpleNamespace(gl=gl, TreeMap=dict)
from contracts import main as m


class Rules(unittest.TestCase):
    def setUp(self):
        gl.message.sender_address = "0x" + "1" * 40
        self.key = m.sender() + "/1"
        self.other = "0x" + "2" * 40
        self.c = m.Millpause()
        self.c.records = {}

    def test_unanchored_response(self):
        gl.nondet.exec_prompt = lambda _: '{"quote":"fabricated","x":"ok"}'
        with self.assertRaises(ValueError):
            m.consensus("An actual statement", "test", {"x": ["ok"]})

    def test_revision_guard(self):
        self.c.records[self.key] = '{"events":[]}'
        with self.assertRaises(ValueError):
            self.c._load(self.key, 1)

    def test_permutation_invariant(self):
        stops = [dict(a=0, b=30, cause="blocked"), dict(a=10, b=20, cause="fault"),
                 dict(a=15, b=35, cause="planned")]
        result = m.allocate(60, stops)
        self.assertEqual(result, m.allocate(60, stops[::-1]))
        self.assertEqual(result["contested"], 20)
        self.assertEqual(result["minutes"]["fault"], 5)
        self.assertEqual(sum(result["minutes"].values()), 60)
        self.assertEqual(result["availability_bp"], 6250)

    def test_zero_denominator(self):
        result = m.allocate(60, [dict(a=0, b=60, cause="planned")])
        self.assertIsNone(result["availability_bp"])
