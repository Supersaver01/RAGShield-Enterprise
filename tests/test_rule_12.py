import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_12 import Rule12
class TestRule12(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'data_retention_days': 31}); self.assertIsNotNone(Rule12().evaluate(asset))
