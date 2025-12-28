import unittest
from ragshield_enterprise.engine.normalizer import normalize_inventory
class TestNormalizer(unittest.TestCase):
    def test_list(self): self.assertEqual(normalize_inventory([]), [])
