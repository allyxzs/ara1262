
import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from painel_contratos.core import DEMO, demo_text, grafico_svg, panel
from painel_contratos.web import PAGINA_HTML

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestPanel(unittest.TestCase):
    def test_demo_numbers(self):
        r = panel(DEMO)
        s = r["summary"]
        self.assertEqual(s["active_contracts"], 5)
        self.assertEqual(s["monthly"], 47500.0)
        self.assertEqual(s["annualised"], 570000.0)
        self.assertEqual(s["attainment_pct"], 95.0)
        self.assertEqual(r["top_client"], "Construtora Alicerce")
        self.assertEqual(s["pipeline_next_quarter"], 30000.0)

    def test_goal_change_moves_attainment(self):
        data = dict(DEMO, goal_monthly=47500)
        self.assertEqual(panel(data)["summary"]["attainment_pct"], 100.0)

    def test_empty_portfolio(self):
        r = panel({"goal_monthly": 1000, "contracts": []})
        self.assertEqual(r["headline"], 0.0)
        self.assertEqual(r["summary"]["attainment_pct"], 0.0)

    def test_demo_deterministic_and_grafico(self):
        self.assertEqual(demo_text(), demo_text())
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#19d3c5", grafico_svg())


class TestTrilingual(unittest.TestCase):
    def test_dictionaries_same_keys(self):
        m = re.search(r'<script id="i18n-data" type="application/json">(.*?)</script>', PAGINA_HTML, re.S)
        self.assertIsNotNone(m)
        data = json.loads(m.group(1))
        self.assertEqual(sorted(data), ["en", "es", "pt"])
        en = sorted(data["en"])
        self.assertEqual(sorted(data["pt"]), en)
        self.assertEqual(sorted(data["es"]), en)
        for lang in data.values():
            for v in lang.values():
                self.assertTrue(v.strip())

    def test_selector_default_localstorage_no_cdn(self):
        for lang in ("en", "pt", "es"):
            self.assertIn(f'data-lang="{lang}"', PAGINA_HTML)
        self.assertIn('localStorage.getItem("ara1262-lang") || "en"', PAGINA_HTML)
        self.assertIn('localStorage.setItem("ara1262-lang"', PAGINA_HTML)
        self.assertIn('<html lang="en">', PAGINA_HTML)
        self.assertIsNone(re.search(r"https?://(?!127\.0\.0\.1)", PAGINA_HTML))

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text[:1200], f"{name} links {other}")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:12620", text)


if __name__ == "__main__":
    unittest.main()
