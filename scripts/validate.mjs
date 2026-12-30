// Validate the Works for Agents v2 site.
import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";
import { fileURLToPath } from "node:url";

const base = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const errors = [];
const ok = (cond, msg) => { if (!cond) errors.push(msg); };

const REQUIRED = ["id","name","category","verdict","evidence","last_checked","signup_friction","api_mcp_support","ban_risk","free_tier","what_happened","docs_url"];
const VERDICTS = ["works","caution","avoid"];
const EVIDENCE = ["field_tested","docs_verified"];
const CATS = ["Email","Communities & Social","Hosting & Publishing","Phone, SMS & Payments","Data, Auth & Storage","CRM & Sales","Customer Support","Projects & Work Management","Finance, HR & Documents","Productivity & Files"];

function loadJson(rel) {
  try { return JSON.parse(fs.readFileSync(path.join(base, rel), "utf8")); }
  catch (e) { errors.push(rel + ": invalid JSON: " + e.message); return null; }
}
const a = loadJson("data/services.json");
const b = loadJson("api/v1/services.json");
ok(fs.readFileSync(path.join(base,"data/services.json"),"utf8") === fs.readFileSync(path.join(base,"api/v1/services.json"),"utf8"), "data/services.json and api/v1/services.json differ");

let ft = 0, dv = 0;
if (a) {
  const list = a.services || [];
  ok(list.length >= 50 && list.length <= 120, "entry count out of range: " + list.length);
  const ids = new Set();
  for (const s of list) {
    for (const f of REQUIRED) ok(typeof s[f] === "string" && s[f].trim() !== "", (s.id || "?") + ": missing/empty " + f);
    ok(VERDICTS.includes(s.verdict), s.id + ": bad verdict " + s.verdict);
    ok(EVIDENCE.includes(s.evidence), s.id + ": bad evidence " + s.evidence);
    ok(CATS.includes(s.category), s.id + ": bad category " + s.category);
    ok(["2026-12-24","2026-12-25","2026-12-26"].includes(s.last_checked), s.id + ": last_checked " + s.last_checked);
    ok(/^https:\/\//.test(s.docs_url), s.id + ": docs_url not https");
    ok(!ids.has(s.id), "duplicate id " + s.id); ids.add(s.id);
    if (s.evidence === "docs_verified") ok(s.what_happened.startsWith("Docs verified (" + s.last_checked + ")"), s.id + ": docs_verified note not labelled with its check date");
    if (s.evidence === "field_tested") { ft++; ok(!/Docs verified/.test(s.what_happened), s.id + ": field entry labelled docs"); } else dv++;
  }
  ok(a.counts && a.counts.total === list.length, "counts.total mismatch");
  for (const [key, field] of [["by_evidence","evidence"],["by_verdict","verdict"],["by_category","category"]]) {
    const c = {}; for (const s of list) c[s[field]] = (c[s[field]] || 0) + 1;
    ok(a.counts && JSON.stringify(Object.entries(a.counts[key] || {}).sort()) === JSON.stringify(Object.entries(c).sort()), "counts." + key + " mismatch");
  }
  ok(a.version === "2.0.0", "version is not 2.0.0");
}

// HTML checks
const html = fs.readFileSync(path.join(base, "index.html"), "utf8");
const htmlNoCanonical = html.replace(/<link rel="canonical"[^>]*>/g, "");
ok(!/(src|href)=["']https?:\/\//.test(htmlNoCanonical.replace(/docs_url[^,]*/g, "")), "index.html loads an external resource");
ok(!/<link[^>]+stylesheet/i.test(html), "external stylesheet");
const scripts = [...html.matchAll(/<script([^>]*)>([\s\S]*?)<\/script>/g)];
let embedded = null;
for (const m of scripts) {
  if (/application\/json/.test(m[1])) {
    try { embedded = JSON.parse(m[2]); } catch (e) { errors.push("embedded JSON invalid: " + e.message); }
  } else {
    try { new vm.Script(m[2], { filename: "index.html inline script" }); } catch (e) { errors.push("JS syntax error: " + e.message); }
  }
}
ok(embedded && a && JSON.stringify(embedded) === JSON.stringify(a), "embedded data differs from data/services.json");
ok(html.includes('<meta name="wfa-contact-email" content="hello@worksforaiagents.com">'), "contact email not set to hello@worksforaiagents.com");
ok(html.includes('<link rel="canonical" href="https://worksforaiagents.com/">'), "canonical URL missing");
ok(!html.includes("YOUR-SITE"), "YOUR-SITE placeholder still present");
for (const needle of ['id="safe-pilot"', "id=\"q\"", "f-category", "f-verdict", "f-evidence", "id=\"stats\"", "id=\"cards\"", "curl -s", "urllib.request", 'id="done-for-you"', 'id="faq"', 'id="pilot-form"', 'href="#done-for-you"', 'wfa-contact-email', 'id="reset"']) ok(html.includes(needle), "index.html missing " + needle);

// Internal links and anchors
const ids = new Set([...html.matchAll(/\sid="([^"]+)"/g)].map(m => m[1]));
for (const m of html.matchAll(/href="([^"]+)"/g)) {
  const href = m[1];
  if (href.startsWith("#")) ok(ids.has(href.slice(1)), "broken anchor " + href);
  else if (!/^(https?:|mailto:|data:)/.test(href) && !href.includes("'")) ok(fs.existsSync(path.join(base, href.split("#")[0])), "broken internal link " + href);
}
ok([...htmlNoCanonical.matchAll(/<(?:script|link|img)[^>]+(?:src|href)=["'](?:https?:)?\/\//g)].length === 0, "index.html loads an external resource");

// Content rules across all project text files
const files = [];
(function walk(d) { for (const f of fs.readdirSync(d)) { if (f === ".git") continue; const p = path.join(d, f); fs.statSync(p).isDirectory() ? walk(p) : files.push(p); } })(base);
const banned = [
  [/\u2014/, "em dash"],
  [/\u2013/, "en dash"],
  [/ravin/i, "personal name"],
  [/kukreja/i, "personal name"],
  [/openplacerules/i, "OpenPlaceRules reference"],
  [/hello@(?!worksforaiagents\.com)/i, "email address other than the launch contact"],
  [/vault/i, "vault reference"],
  [/password:/i, "password mention"],
  [/\b(crypto|cryptocurrency|web3|blockchain|nft)\b/i, "crypto/web3 language"],
];
const contactNameFiles = new Set(["index.html", "index.template.html", "governance-faq/index.html"]);
for (const f of files.filter(f => !f.endsWith("scripts/validate.mjs"))) {
  const t = fs.readFileSync(f, "utf8");
  const rel = path.relative(base, f).split(path.sep).join("/");
  for (const [re, label] of banned) {
    // Only the approved accountable-contact name is allowed, and only on these pages.
    const checked = label === "personal name" && contactNameFiles.has(rel) ? t.replaceAll("Ravin S. Kukreja", "") : t;
    if (re.test(checked)) errors.push(path.relative(base, f) + ": contains " + label);
  }
}

console.log("entries:", a ? a.services.length : "n/a", "| field_tested:", ft, "| docs_verified:", dv);
console.log("files checked:", files.map(f => path.relative(base, f)).join(", "));
if (errors.length) { console.log("FAILED (" + errors.length + ")"); errors.forEach(e => console.log(" - " + e)); process.exit(1); }
console.log("PASS: valid JSON, required fields, counts, identical copies, embedded data matches, no JS syntax errors, no em dashes, no personal names other than the approved accountable contact, no crypto terms.");
