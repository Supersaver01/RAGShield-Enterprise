import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_04 import Rule04
class TestRule04(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'citation_required': False}); self.assertIsNotNone(Rule04().evaluate(asset))
