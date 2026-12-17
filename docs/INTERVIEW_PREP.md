# Interview Preparation — `shopify-liquid-seo-auditor`

- **Category:** Ecommerce and Retail Operations
- **Target Role:** Ecommerce / Shopify Expert
- **Problem Solved:** Audits rendered storefront HTML for canonical link tags, `Product` JSON-LD structured data, and missing image `alt` attributes.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
