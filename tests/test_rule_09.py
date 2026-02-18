import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_09 import Rule09
class TestRule09(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'chunk_encryption': False}); self.assertIsNotNone(Rule09().evaluate(asset))
