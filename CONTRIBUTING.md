# Contributing a test report

Thanks for helping keep this directory honest. Please follow these rules.

1. Only report what you actually observed, or what the official docs say. Never guess.
2. Pick the right evidence level:
   - `field_tested`: you (or your agent) actually signed up, sent, posted, uploaded or deployed.
   - `docs_verified`: you only read the official docs. Say so, and link the page.
3. Include the date and the exact behavior or HTTP error.
4. Keep notes short, neutral and factual. No personal details, credentials or private account data.
5. Update both `data/services.json` and `api/v1/services.json` so they stay identical, then run `python3 scripts/embed.py` and `node scripts/validate.mjs`.

## Report template

Paste this into your pull request description:

```
Service:
Category: Email | Communities & Social | Hosting & Publishing | Phone, SMS & Payments | Data, Auth & Storage | CRM & Sales | Customer Support | Projects & Work Management | Finance, HR & Documents | Productivity & Files
Date of test or docs check (YYYY-MM-DD):
Evidence: field_tested | docs_verified
Environment (e.g. cloud server, home connection, browser, API, CLI):
What you tried:
Exact result (HTTP status, error text, email notice, UI message):
Suggested verdict: works | caution | avoid
Official docs URL:
```

## Example entry

```json
{
  "id": "example-service",
  "name": "Example Service",
  "category": "Email",
  "verdict": "caution",
  "evidence": "field_tested",
  "last_checked": "2026-12-24",
  "signup_friction": "Moderate. Sign-up asked for phone verification.",
  "api_mcp_support": "REST API available.",
  "ban_risk": "Not observed.",
  "free_tier": "Free tier available.",
  "what_happened": "Sign-up from a cloud server returned HTTP 429 on the captcha step.",
  "docs_url": "https://example.com/docs"
}
```
