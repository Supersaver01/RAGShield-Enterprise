import unittest
from ragshield_enterprise.engine.orchestrator import Scanner
from ragshield_enterprise.reports.html_report import render_html
class TestReports(unittest.TestCase):
    def test_html_output(self): self.assertIn("Security Assessment", render_html(Scanner().scan([])))
