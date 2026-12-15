"""Audits Shopify HTML/Liquid product pages for SEO metadata, Product JSON-LD, and image alt tags."""

from __future__ import annotations

import re


def audit_storefront_html(html: str) -> dict:
    issues: list[str] = []
    if "<link rel=\"canonical\"" not in html and "<link rel='canonical'" not in html:
        issues.append("missing_canonical")
    if "application/ld+json" not in html or "Product" not in html:
        issues.append("missing_product_jsonld")
    imgs = re.findall(r"<img\b[^>]*>", html, re.IGNORECASE)
    missing_alt = sum(1 for tag in imgs if "alt=" not in tag.lower())
    if missing_alt:
        issues.append(f"images_missing_alt:{missing_alt}")
    return {"passed": len(issues) == 0, "issues": issues}
