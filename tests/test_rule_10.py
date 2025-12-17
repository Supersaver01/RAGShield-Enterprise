import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_10 import Rule10
class TestRule10(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'vector_store_public': True}); self.assertIsNotNone(Rule10().evaluate(asset))
