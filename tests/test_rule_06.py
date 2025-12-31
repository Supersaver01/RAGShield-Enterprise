import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_06 import Rule06
class TestRule06(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'retrieval_top_k': 21}); self.assertIsNotNone(Rule06().evaluate(asset))
