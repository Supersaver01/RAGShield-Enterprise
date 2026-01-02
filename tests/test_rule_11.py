import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_11 import Rule11
class TestRule11(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'user_context_required': False}); self.assertIsNotNone(Rule11().evaluate(asset))
