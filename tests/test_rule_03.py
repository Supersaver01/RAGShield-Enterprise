import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_03 import Rule03
class TestRule03(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'prompt_injection_detected': True}); self.assertIsNotNone(Rule03().evaluate(asset))
