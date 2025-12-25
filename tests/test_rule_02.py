import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_02 import Rule02
class TestRule02(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'pii_detected': True}); self.assertIsNotNone(Rule02().evaluate(asset))
