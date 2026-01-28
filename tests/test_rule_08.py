import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_08 import Rule08
class TestRule08(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'source_provenance': False}); self.assertIsNotNone(Rule08().evaluate(asset))
