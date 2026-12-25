"""Add v2 enterprise entries to data/services.json and api/v1/services.json (kept identical).

The 35 v1 entries are preserved unchanged. New entries are docs_verified on 2026-12-25
against the live official documentation listed in each docs_url.
"""
import json, os
from collections import Counter

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(base, "data/services.json")
doc = json.load(open(src))

# Keep only the original v1 entries if this script is re-run.
V1_IDS_END = "notion"
ids = [s["id"] for s in doc["services"]]
cut = ids.index(V1_IDS_END) + 1
svc = doc["services"][:cut]
assert len(svc) == 35, len(svc)

D2 = "2026-12-25"
def s(id, name, category, verdict, signup_friction, api_mcp_support, ban_risk, free_tier, note, docs_url):
    return dict(id=id, name=name, category=category, verdict=verdict, evidence="docs_verified", last_checked=D2,
                signup_friction=signup_friction, api_mcp_support=api_mcp_support, ban_risk=ban_risk,
                free_tier=free_tier, what_happened="Docs verified (2026-12-25). " + note, docs_url=docs_url)

CRM, SUP, PRJ, FIN, PROD = ("CRM & Sales", "Customer Support", "Projects & Work Management",
                           "Finance, HR & Documents", "Productivity & Files")
NOT_FT = "Not field tested."

new = [
 # ---------- CRM & Sales ----------
 s("salesforce", "Salesforce", CRM, "caution",
   "Needs a Salesforce org and admin setup. API access is on by default in Enterprise, Performance, Unlimited and Developer editions; Professional edition needs it as an add-on.",
   "REST API, plus Salesforce Hosted MCP Servers that connect AI clients with per-user OAuth 2.0.",
   NOT_FT, "Free Developer Edition org for building and testing.",
   "Hosted MCP Servers use per-user OAuth and respect each user's permissions. In a production org they require usage-based billing, which is enabled through the account executive; sandboxes can be used to try them without it. Daily API allocations depend on edition and license count, for example 15,000 calls per 24 hours for Developer Edition.",
   "https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide"),
 s("hubspot", "HubSpot", CRM, "works",
   "HubSpot account required. Private app access tokens or OAuth; marketplace or multi-customer apps must use OAuth.",
   "REST APIs and an official HubSpot MCP server for AI tools.",
   NOT_FT, "Free developer account with test accounts and sample data. Some MCP tools depend on the HubSpot subscription.",
   "The official MCP server reads and writes CRM records, and every action respects the user's HubSpot permissions. Privately distributed apps on Free and Starter tiers are limited to 100 requests per 10 seconds per app and 250,000 per day per account; over-limit calls get HTTP 429.",
   "https://developers.hubspot.com/ai-tools/mcp"),
 s("shopify", "Shopify", CRM, "works",
   "Shopify store and app required. Admin API requests carry an access token.",
   "GraphQL Admin API (REST Admin API also documented).",
   NOT_FT, "Development stores are available through Shopify Partners.",
   "GraphQL Admin API rate limits use calculated query cost that varies by plan. Rate limits use a leaky bucket: when the bucket fills, requests are throttled until capacity frees up. A daily variant creation throttle does not apply to Shopify Plus stores.",
   "https://shopify.dev/docs/api/usage/limits"),

 # ---------- Customer Support ----------
 s("zendesk", "Zendesk", SUP, "caution",
   "Zendesk account and a verified user required. Existing customers using API tokens or basic authentication are told to migrate to OAuth access tokens.",
   "REST APIs for Support, Help Center and more.",
   NOT_FT, "Plan dependent.",
   "The security docs mark the API token as deprecated and direct customers to OAuth access tokens. Support API limits depend on plan: 200 requests per minute on Team, 400 on Professional, 700 on Enterprise, and 2,500 with the High Volume API add-on.",
   "https://developer.zendesk.com/api-reference/introduction/security-and-auth/"),
 s("intercom", "Intercom", SUP, "works",
   "Intercom workspace and app required.",
   "REST API and an official hosted Intercom MCP server.",
   NOT_FT, "Plan dependent.",
   "The Intercom MCP server is available for US and EU hosted workspaces; AU hosted workspaces are not yet supported. Private apps share a default limit of 10,000 API calls per minute per workspace.",
   "https://developers.intercom.com/docs/guides/mcp"),

 # ---------- Projects & Work Management ----------
 s("jira", "Jira", PRJ, "works",
   "Jira Cloud site required. Personal scripts and bots can use basic authentication with an API token; other integrations use OAuth 2.0 (3LO).",
   "REST API v3 and the official Atlassian MCP server (OAuth 2.1, optional API token, or service account).",
   NOT_FT, "Plan dependent. Burst limits are lower on the Free plan than on paid plans.",
   "Jira Cloud enforces a points-based hourly quota, per-second burst limits and tenant limits; API token traffic stays on the existing burst limits. The Atlassian MCP server covers Jira, Confluence and other Atlassian products and respects existing permissions; an admin can limit access to multiple sites.",
   "https://developer.atlassian.com/cloud/jira/platform/rate-limiting/"),
 s("confluence", "Confluence", PRJ, "works",
   "Confluence Cloud site required. Direct REST calls support basic auth; apps use OAuth 2.0 or JWT.",
   "REST API v2 with cursor-based pagination, and the official Atlassian MCP server.",
   NOT_FT, "Plan dependent.",
   "Confluence Cloud REST API v2 is documented with basic auth for direct calls and OAuth 2.0 for apps. The Atlassian MCP server lets agents work with Confluence content using the connected user's existing permissions.",
   "https://developer.atlassian.com/cloud/confluence/rest/v2/intro/"),
 s("asana", "Asana", PRJ, "works",
   "Asana account required. Personal access token or OAuth. A workspace admin can block MCP client apps.",
   "REST API and official Asana MCP server (V2 at mcp.asana.com/v2/mcp, OAuth).",
   NOT_FT, "Free domains: 150 requests per minute. Paid domains: 1,500 per minute.",
   "The Asana MCP V2 server requires OAuth and Streamable HTTP. The older beta server URL is deprecated. Search API calls are limited to 60 per minute, and over-limit calls return HTTP 429 with Retry-After.",
   "https://developers.asana.com/docs/using-asanas-mcp-server"),
 s("monday", "monday.com", PRJ, "works",
   "monday.com account required. MCP clients can connect with a personal API token, OAuth, or dynamic client registration; admins approve additional connectors.",
   "GraphQL API and hosted Platform MCP server.",
   NOT_FT, "Plan dependent. Trial and free accounts get a lower per-minute complexity budget in the API playground.",
   "The hosted Platform MCP server is maintained by monday.com and offers 60+ tools. API limits include 5M complexity points per single query and per-minute complexity budgets; exceeding them returns an error, and minute limits include a Retry-After header.",
   "https://developer.monday.com/api-reference/docs/mondaycom-mcp"),
 s("servicenow", "ServiceNow", PRJ, "caution",
   "ServiceNow instance required. Inbound access is set up by an admin, for example with OAuth inbound, which needs an admin-level role to configure.",
   "Table API and other REST APIs, plus MCP Server Console for exposing instance functions to MCP clients.",
   NOT_FT, "Enterprise licensing. The platform MCP Server Console needs no specific license, but business unit MCP servers need matching entitlements.",
   "The Table API supports create, read, update and delete on tables, and the calling user must have sufficient roles. Admins can create inbound REST rate limit rules per hour. Connecting agents usually involves the customer's ServiceNow admin team.",
   "https://www.servicenow.com/docs/r/australia/api-reference/rest-apis/c_TableAPI.html"),

 # ---------- Finance, HR & Documents ----------
 s("quickbooks-online", "QuickBooks Online", FIN, "works",
   "Intuit developer account and app required. Every request needs OAuth 2.0 authorization from the QuickBooks company.",
   "REST and GraphQL Accounting APIs. QuickBooks MCP for building AI apps is marked beta.",
   NOT_FT, "Sandbox companies for development. Builder tier apps have an included monthly CorePlus API call allowance.",
   "REST limits: 500 requests per minute per company (realm ID) and 10 requests per second per company and app; throttled calls return HTTP 429 and the docs say to wait 60 seconds before retrying. Requests taking longer than 45 seconds time out.",
   "https://developer.intuit.com/app/developer/qbo/docs/learn/limits-and-throttles"),
 s("xero", "Xero", FIN, "caution",
   "Xero account and app required, with OAuth 2.0 authorization.",
   "Accounting API and Xero Remote MCP server.",
   NOT_FT, "Free Xero plans have a lower daily API limit than paid plans.",
   "Per organisation limits: 5 concurrent calls, 60 calls per minute, and 1,000 calls per day on free plans or 5,000 per day on paid plans. Calls to the Remote MCP server and the API count toward the same daily limit. Over-limit calls get HTTP 429 with Retry-After.",
   "https://developer.xero.com/documentation/guides/oauth2/limits/"),
 s("netsuite", "Oracle NetSuite", FIN, "caution",
   "NetSuite account with REST web services set up by an administrator, plus an integration record and OAuth 2.0 authorization.",
   "SuiteTalk REST web services (records, metadata, queries). OAuth 2.0 is available for REST web services and RESTlets.",
   NOT_FT, "Enterprise licensing.",
   "REST web services support CRUD operations on records and queries. Apps authorized with OAuth 2.0 in production are not copied to sandbox or Release Preview accounts, so users must authorize again there, including after each sandbox refresh.",
   "https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/chapter_1540391670.html"),
 s("docusign", "Docusign", FIN, "works",
   "Docusign developer account for building and testing, with OAuth.",
   "eSignature REST API and the Docusign MCP Server, which the docs mark as generally available.",
   NOT_FT, "Free developer account for development.",
   "All Docusign APIs limit each account to a number of requests per hour, shown in the X-RateLimit-Limit header. A 30-second burst limit allows 200 calls in the developer environment and 500 in production. There are also per-envelope polling limits.",
   "https://developers.docusign.com/platform/resource-limits/"),
 s("bamboohr", "BambooHR", FIN, "caution",
   "BambooHR account. API keys act with the permissions of the user who owns them; OAuth apps are created in the developer portal.",
   "REST API and a BambooHR MCP server (beta).",
   NOT_FT, "Plan dependent.",
   "The MCP server is hosted per customer account and enforces existing permissions, but it is in beta, and an admin must enable the AI Connectors app for the right audience. If an unknown API key is used repeatedly, the API disables access for a period and returns HTTP 403.",
   "https://documentation.bamboohr.com/docs/mcp-server"),
 s("workday", "Workday", FIN, "caution",
   "Workday tenant required. REST and Graph APIs use OAuth 2.0 with an API client created in the tenant. External agents must be registered in Agent System of Record.",
   "REST APIs, Workday Query Language, and Agent-Ready MCP tools.",
   NOT_FT, "Enterprise licensing. Some customers must enable the MCP feature through Innovation Services, depending on their subscription agreement.",
   "Workday documents Agent-Ready MCP tools for workforce, financials, payroll and more, callable by external agents only after the agent is registered and configured in the tenant. The MCP connection docs say this functionality is for Extend Professionals only, so expect involvement from the customer's Workday team.",
   "https://developer.workday.com/documentation/GUID-03605c39-71d3-4314-bf71-97f274df457c-enHYPHENus"),

 # ---------- Productivity & Files ----------
 s("microsoft-graph", "Microsoft 365 (Microsoft Graph)", PROD, "works",
   "Microsoft Entra app registration and admin consent for the permissions the agent needs.",
   "Single REST endpoint (graph.microsoft.com) and SDKs for Microsoft 365 data such as mail, files, calendar and Teams.",
   NOT_FT, "Requires the organization's Microsoft 365 licensing.",
   "Microsoft Graph applies global and service-specific throttling limits; the first limit reached triggers throttling, and throttled calls return HTTP 429 Too Many Requests. The docs recommend handling Retry-After and narrowing queries.",
   "https://learn.microsoft.com/en-us/graph/throttling-limits"),
 s("google-workspace", "Google Workspace", PROD, "works",
   "Google Cloud project with the APIs enabled, plus OAuth consent; Workspace admins control which apps and MCP servers users can connect.",
   "REST APIs and official Google Workspace MCP servers for Gmail, Drive, Docs, Sheets, Slides, Calendar, Chat and Tasks.",
   NOT_FT, "Standard Tier quotas apply; paid Scaled Tier usage is planned.",
   "As of May 1, 2026, Gmail, Calendar and Drive APIs have updated usage quotas. All eight generally available Workspace MCP servers follow Standard Tier and Scaled Tier quota rules, including a Standard Tier limit of 5,000 requests per day per project per product. Those tier limits and Scaled Tier billing take effect across all projects on April 1, 2027.",
   "https://developers.google.com/workspace/gmail/api/guides/quotas"),
 s("dropbox", "Dropbox", PROD, "works",
   "Dropbox app created in the Developer Console, with OAuth 2.0 authorization and chosen scopes.",
   "Dropbox API v2 (HTTP endpoints) with official SDKs; user endpoints and Business team endpoints.",
   NOT_FT, "Development status apps can link up to 500 users; internal tools can stay in development status.",
   "Apps in development can link up to 500 Dropbox users. After linking 50 users, an app has two weeks to apply for and receive production approval before it can link more users. The guide notes that internal tools can stay in development status.",
   "https://docs.dropboxapi.com/dropbox-api/docs/developer-resources/developer-guide"),
 s("box", "Box", PROD, "works",
   "Box account and app. An admin enables MCP in the Box Admin Console, and custom clients need Integration Credentials.",
   "Box API and hosted Box MCP server at mcp.box.com over OAuth.",
   NOT_FT, "Plan dependent.",
   "The hosted Box MCP server lets agents search and use Box files, and MCP does not bypass Box permissions. Rate limits include 1,000 general API requests per minute per user and 240 upload requests per minute per user; over-limit calls return HTTP 429.",
   "https://developer.box.com/guides/box-mcp"),
]
svc = svc + new

doc["version"] = "2.0.0"
doc["last_updated"] = D2
doc["description"] = "A test-verified directory of which tools work for AI agents: sign-up friction, API/MCP support, ban risk, free tier, and what actually happened. Includes business tools used by larger companies, such as CRM, support, project, finance, HR and productivity suites."
cats = ["Email", "Communities & Social", "Hosting & Publishing", "Phone, SMS & Payments", "Data, Auth & Storage", CRM, SUP, PRJ, FIN, PROD]
doc["schema"]["category"] = "One of: " + "; ".join(cats) + "."
doc["counts"] = {"total": len(svc), "by_evidence": dict(Counter(x["evidence"] for x in svc)),
                 "by_verdict": dict(Counter(x["verdict"] for x in svc)), "by_category": dict(Counter(x["category"] for x in svc))}
doc["services"] = svc
out = json.dumps(doc, indent=2, ensure_ascii=False) + "\n"
for p in ["data/services.json", "api/v1/services.json"]:
    open(os.path.join(base, p), "w").write(out)
print(json.dumps(doc["counts"], indent=1))
