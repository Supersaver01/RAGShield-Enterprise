import unittest
from ragshield_enterprise.utils.validation import is_safe_identifier
class TestValidation(unittest.TestCase):
    def test_identifier(self): self.assertTrue(is_safe_identifier("asset-01")); self.assertFalse(is_safe_identifier("../etc"))
