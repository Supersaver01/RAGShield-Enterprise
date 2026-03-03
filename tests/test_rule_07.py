import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_07 import Rule07
class TestRule07(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'output_filter': False}); self.assertIsNotNone(Rule07().evaluate(asset))
