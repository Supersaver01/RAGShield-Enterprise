import unittest
from ragshield_enterprise.engine.baseline import compare_with_baseline
from ragshield_enterprise.models.finding import Finding
class TestBaseline(unittest.TestCase):
    def test_new_finding(self): self.assertEqual(len(compare_with_baseline([Finding("R","low","t","d","a","a","e","r")], [])),1)
