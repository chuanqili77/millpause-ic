"""Offline state-machine tests. The prompt boundary is a controlled fixture."""
import json
import sys
import unittest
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

        self.owner = m.sender()
        self.third = "0x" + "3" * 40

    def sign(self, address):
        gl.message.sender_address = address

    def state(self):
        return json.loads(self.c.inspect_record(self.key))

    def answer(self, finding):
        def fake(prompt):
            payload = json.loads(prompt[prompt.index('{"findings"'):])
            return json.dumps({"finding": finding, "quotes": payload["documents"]})
        gl.nondet.exec_prompt = fake

    def test_bad_anchor(self):
        gl.nondet.exec_prompt = lambda _: '{"quotes":["wrong"],"finding":"ok"}'
        with self.assertRaises(ValueError):
            m.judge("rule", ["signed note"], {"ok": "ACCEPT"})

    def test_roles(self):
        with self.assertRaises(ValueError):
            m.participants(self.other, self.other.upper())

    def test_revision(self):
        self.c.records[self.key] = '{"events":[]}'
        with self.assertRaises(ValueError):
            self.c._load(self.key, 1)

    def incident(self, finding):
        self.c.incident(1, self.other, self.third, 5, 11)
        self.answer(finding)
        for i, w in enumerate([self.owner, self.other, self.third]):
            self.sign(w)
            self.c.report(self.key, i, "Incident detail " + str(i))

    def test_conservation(self):
        for cost in range(101):
            for label in ["OP", "MT", "SU", "OP+MT", "MT+SU", "OP+SU", "HOLD"]:
                self.assertEqual(sum(m.allocate(cost, label).values()), cost)
        self.assertEqual(m.allocate(55, "OP+MT")["reserve"], 1)

    def test_corroboration(self):
        self.incident("late")
        self.c.review(self.key, 3, "New timed loading receipt.")
        with self.assertRaises(ValueError):
            self.c.answer(self.key, 4, "Self certification denied.")
        self.sign(self.other)
        self.answer("wear")
        self.c.answer(self.key, 4, "Confirmed feeder seizure.")
        self.assertEqual(self.state()["allocation"]["MT"], 55)
        self.assertEqual(self.state()["events"][-1]["delta"]["SU"], -55)

    def test_no_unilateral_close(self):
        self.incident("unknown")
        self.c.review(self.key, 3, "")
        with self.assertRaises(ValueError):
            self.c.review(self.key, 4, "")
        self.sign(self.owner)
        self.c.review(self.key, 4, "")
        self.sign(self.other)
        self.c.review(self.key, 5, "")
        self.assertEqual(self.state()["stage"], "HELD")

    def test_no_duplicate_report(self):
        self.c.incident(1, self.other, self.third, 5, 11)
        self.c.report(self.key, 0, "Line failure occurred.")
        with self.assertRaises(ValueError):
            self.c.report(self.key, 1, "A different statement.")
