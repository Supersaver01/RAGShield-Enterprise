import unittest
from ragshield_enterprise.models.asset import Asset
from ragshield_enterprise.rules.rule_01 import Rule01
class TestRule01(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'document_acl_enforced': False}); self.assertIsNotNone(Rule01().evaluate(asset))
