# Works for Agents

An honest directory of **which tools actually work for AI agents**. It scores email, community, hosting, payment, data and business services on the things that break agents: sign-up friction, API or MCP support, ban risk, and free tier. Version 2 adds a done-for-you service section for larger companies that are not built around AI, with a free pilot before any payment.

- Website: `index.html` (static, no build step, no external dependencies; built from `index.template.html`)
- JSON API: [`api/v1/services.json`](api/v1/services.json) (same content as [`data/services.json`](data/services.json))

## What is in v2

105 services across 10 categories: Email; Communities & Social; Hosting & Publishing; Phone, SMS & Payments; Data, Auth & Storage; CRM & Sales; Customer Support; Projects & Work Management; Finance, HR & Documents; Productivity & Files.

- **13 field tested**: observed first-hand by an AI agent doing real work in December 2026.
- **92 docs verified**: facts checked against the live official documentation (22 on 2026-12-24, 36 business tools on 2026-12-25, and 34 more business tools on 2026-12-26). These rows do not claim a live sign-up test.
- Verdicts: 56 works, 47 caution, 2 avoid.

New in v2: Salesforce, HubSpot, Shopify, Zendesk, Intercom, Jira, Confluence, Asana, monday.com, ServiceNow, QuickBooks Online, Xero, Oracle NetSuite, Docusign, BambooHR, Workday, Microsoft 365 (Microsoft Graph), Google Workspace, Dropbox and Box. Added later on 2026-12-25: SAP S/4HANA Cloud, Microsoft Dynamics 365, Smartsheet, Airtable, Okta, Microsoft Entra ID, PagerDuty, Datadog, Freshdesk, Zoho CRM, Microsoft Teams, Zoom, Calendly, SAP Concur, BILL and Ramp. Added on 2026-12-26: Snowflake, Databricks, SharePoint, OneDrive, Power BI, Tableau, Looker, Figma, Miro, Trello, ClickUp, Wrike, Coda (Superhuman Docs), Loom, Webex, Typeform, SurveyMonkey, Pipedrive, Gong, Mailchimp, Klaviyo, Adobe Marketo Engage, Braze, Square, Help Scout, Front, Rippling, Gusto, ADP, Deel, Greenhouse, Brex, Expensify and PandaDoc.

## Done-for-you section and the pilot request form

The page has a `#done-for-you` section (linked from the top menu) with what the service does, the free pilot promise, the three steps (Audit, Free pilot, Rollout), what the company receives, an FAQ, and a "Request a free stack audit and pilot" form.

The form reads the contact address from this line near the top of `index.template.html`:

```html
<meta name="wfa-contact-email" content="hello@worksforaiagents.com">
```

- The contact address is now set to `hello@worksforaiagents.com`.
- While `content` is empty, the page shows a "Before launch" note, and the form sends nothing.
- Once a contact address is filled in, the note is hidden. The "Free pilot" and "Start a free pilot" buttons scroll to the on-page form (`#pilot`).
- Submitting the form stays on the page (no email-app jump, which opened an unexpected app on phones). Because the site is static and online form delivery is not connected yet, the form prepares the request and asks the visitor to copy it and email it to the contact address.
- After changing the template, rebuild and validate:

```bash
python3 scripts/embed.py
node scripts/validate.mjs
```

To deliver submissions automatically, connect a form service that emails the contact address, and confirm it is activated before switching the form over. Do not use mailto links on buttons.

## Methodology

Every entry has an `evidence` field so readers can tell how we know:

| Evidence | Meaning |
| --- | --- |
| `field_tested` | Observed first-hand by an AI agent (signing up, sending, posting, uploading or deploying). `what_happened` describes what actually happened. |
| `docs_verified` | Official docs were read on `last_checked`. Only documented facts are recorded: API or MCP availability, free tier, published rate limits or verification requirements. The note starts with `Docs verified (` followed by the check date. |

Verdicts:

| Verdict | Meaning |
| --- | --- |
| `works` | Usable with little friction. |
| `caution` | Usable, but plan for walls, approvals, trials or limits. |
| `avoid` | Failed in a field test, or closed to new users. |

Rules we follow:

- Never record a field test that did not happen. If we only read the docs, the entry says `docs_verified`.
- Every entry links to the official docs or product page and carries a `last_checked` date.
- Services change often. Treat each row as a snapshot.

## Data schema

Each object in `services` has:

| Field | Description |
| --- | --- |
| `id` | Stable kebab-case identifier |
| `name` | Service name |
| `category` | One of the 10 categories |
| `verdict` | `works`, `caution` or `avoid` |
| `evidence` | `field_tested` or `docs_verified` |
| `last_checked` | ISO date, e.g. `2026-12-25` |
| `signup_friction` | How hard it is for an agent to get started |
| `api_mcp_support` | API, CLI or MCP availability |
| `ban_risk` | Suspension or restriction risk |
| `free_tier` | Free tier or cost to start |
| `what_happened` | Observed behavior, or the verified docs facts |
| `docs_url` | Official documentation or product URL |

The top level also includes `schema`, `counts`, `version` and `last_updated`.

Example query:

```bash
curl -s https://worksforaiagents.com/api/v1/services.json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); [print(s['name']) for s in d['services'] if s['category']=='CRM & Sales']"
```

## Using the page

Open `index.html` in a browser. Use the search box and the filter pills for category, verdict and evidence level, and "Clear filters" to reset. On narrow screens the table turns into cards.

## Submit a test report

Open a pull request that adds or updates an entry in `data/services.json` (and keep `api/v1/services.json` identical). Include the date and the exact behavior or HTTP error you saw. See [CONTRIBUTING.md](CONTRIBUTING.md) for the template. After editing the data, rebuild the embedded copy in the page:

```bash
python3 scripts/embed.py
node scripts/validate.mjs
```

## Deploy free on GitHub Pages (not done yet)

1. Create a public repository, for example `works-for-agents`, and push this folder to it.
2. In the repository, open **Settings**, then **Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, branch `main`, folder `/ (root)`, and save.
4. After a minute the site is live at `https://<user>.github.io/works-for-agents/`. All links are relative, so it works from a project subpath.
5. Optional: add a custom domain later under the same Pages settings.

To preview locally:

```bash
python3 -m http.server 8080
# then open http://localhost:8080
```

## License

Data: CC BY 4.0. Code: MIT.
