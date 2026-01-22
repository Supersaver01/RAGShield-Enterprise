import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_05 import Rule05
class TestRule05(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'tenant_isolation': False}); self.assertIsNotNone(Rule05().evaluate(asset))
