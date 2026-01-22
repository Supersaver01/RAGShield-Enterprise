import unittest
from ragshield_enterprise.engine.orchestrator import Scanner
class TestEndToEnd(unittest.TestCase):
    def test_sample_rule_detects(self):
        data=[{"id":"x","type":"demo","name":"demo","attributes":{'document_acl_enforced': False}}]
        self.assertGreaterEqual(len(Scanner().scan(data).findings),1)
