import unittest

from seo_auditor.auditor import audit_storefront_html


class TestShopifySeoAuditor(unittest.TestCase):
    def test_flags_missing_canonical_jsonld_and_alt(self):
        bad = "<html><body><img src='a.jpg'></body></html>"
        res = audit_storefront_html(bad)
        self.assertFalse(res["passed"])
        self.assertEqual(len(res["issues"]), 3)

        good = "<html><head><link rel=\"canonical\" href=\"https://shop.example/p\"><script type=\"application/ld+json\">{\"@type\":\"Product\"}</script></head><body><img src='a.jpg' alt='Silk scarf'></body></html>"
        self.assertTrue(audit_storefront_html(good)["passed"])


if __name__ == "__main__":
    unittest.main()
