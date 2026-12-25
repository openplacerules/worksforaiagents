import os
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(base, "index.template.html")
h = open(p).read()
if 'id="done-for-you"' in h:
    raise SystemExit("already patched")

def rep(old, new, count=1):
    global h
    assert h.count(old) >= 1, old[:80]
    h = h.replace(old, new, count)

# ---------- styles ----------
css = r'''
.btn{display:inline-block;border-radius:10px;padding:10px 16px;font:inherit;font-weight:600;font-size:14.5px;border:1px solid var(--border);cursor:pointer;text-decoration:none}
.btn:hover{text-decoration:none}
.btn-primary{background:var(--accent);border-color:var(--accent);color:#fff}
.btn-primary:hover{filter:brightness(1.06)}
.btn-ghost{background:var(--surface);color:var(--text)}
.btn-ghost:hover{border-color:var(--accent)}
.hero-actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}
.eyebrow{display:inline-block;font-size:12.5px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--accent);background:var(--accent-soft);border-radius:999px;padding:4px 11px;margin-bottom:14px}
.resetbtn{margin-left:auto}
.offer{margin:56px 0 20px;scroll-margin-top:20px}
.offer-head{max-width:820px}
.offer-head h2{font-size:clamp(24px,3.2vw,32px);margin:0 0 10px;letter-spacing:-.02em;line-height:1.2}
.offer-head p{color:var(--muted);font-size:16px;margin:0}
.promise{display:flex;gap:14px;align-items:flex-start;background:var(--works-bg);border:1px solid var(--border);border-radius:14px;padding:16px 18px;margin:22px 0}
.promise .tick{flex:none;width:30px;height:30px;border-radius:50%;background:var(--works);color:#fff;display:grid;place-items:center;font-weight:700}
.promise b{display:block;font-size:16.5px;margin-bottom:3px}
.promise span{color:var(--text)}
.offer h3.sub{font-size:18px;margin:30px 0 12px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.ocard{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:18px;box-shadow:var(--shadow)}
.ocard h4{margin:0 0 6px;font-size:16px}
.ocard p{margin:0;color:var(--muted);font-size:14.5px}
.step .num{width:30px;height:30px;border-radius:8px;background:var(--accent-soft);color:var(--accent);display:grid;place-items:center;font-weight:700;margin-bottom:10px}
.checks{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(2,1fr);gap:8px 18px}
.checks li{padding-left:26px;position:relative;font-size:14.5px}
.checks li::before{content:"";position:absolute;left:0;top:6px;width:14px;height:14px;border-radius:4px;background:var(--accent-soft);border:2px solid var(--accent)}
.fitbox{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:18px}
.fitbox h4{margin:0 0 8px;font-size:16px}
.faq details{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:12px 16px;margin-bottom:8px}
.faq summary{cursor:pointer;font-weight:600}
.faq details p{margin:8px 0 2px;color:var(--muted)}
.intake{margin-top:30px;background:var(--surface);border:1px solid var(--border);border-radius:16px;padding:24px;box-shadow:var(--shadow);display:grid;grid-template-columns:1fr 1.1fr;gap:26px}
.intake h3{margin:0 0 8px;font-size:21px;letter-spacing:-.01em}
.intake .lead{color:var(--muted);margin:0 0 12px}
.intake ul{margin:0;padding-left:18px;color:var(--muted);font-size:14.5px}
.placeholder-note{margin-top:14px;border:1px dashed var(--caution);background:var(--caution-bg);color:var(--text);border-radius:10px;padding:10px 12px;font-size:13.5px}
.pilot-form{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.pilot-form label{display:block;font-size:13px;font-weight:600;margin-bottom:4px}
.pilot-form input,.pilot-form textarea{width:100%;padding:10px 12px;border:1px solid var(--border);border-radius:9px;background:var(--bg);color:var(--text);font:inherit;font-size:14.5px}
.pilot-form input:focus,.pilot-form textarea:focus{outline:none;border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.pilot-form .full{grid-column:1 / -1}
.pilot-form textarea{min-height:84px;resize:vertical}
.form-status{grid-column:1 / -1;font-size:13.5px;color:var(--muted);margin:0}
.hp{position:absolute;left:-10000px;width:1px;height:1px;overflow:hidden}
@media (max-width:900px){.grid3{grid-template-columns:1fr}.intake{grid-template-columns:1fr}}
@media (max-width:760px){
  .grid2,.checks,.pilot-form{grid-template-columns:1fr}
  .topbar{flex-wrap:wrap}
  .topnav{flex-wrap:wrap;gap:8px 14px}
  .topnav a{display:inline}
  .controls{position:static}
}
'''
rep("</style>", css + "</style>")

# ---------- head ----------
rep("<title>Works for Agents: which tools actually work for AI agents</title>",
    "<title>Works for Agents: which tools actually work for AI agents</title>\n<meta name='wfa-contact-email' content=''>")
rep('with evidence levels and a free JSON API.">',
    'with evidence levels and a free JSON API. Done-for-you setup for larger companies, with a free pilot before any payment.\'">')

# ---------- nav ----------
rep('''      <a href="#directory">Directory</a>
      <a href="#method">Method</a>''', '''      <a href="#directory">Directory</a>
      <a href="#done-for-you">Done-for-you</a>
      <a href="#faq">FAQ</a>
      <a href="#method">Method</a>''')

# ---------- hero ----------
rep('''    <h1>Which tools actually work for AI agents?</h1>
    <p>A small, honest directory of email, community, hosting, payment and data services, scored on the things that break agents: sign-up friction, API or MCP support, ban risk and free tier. Every row says how we know: first-hand field test, or official docs checked on a stated date.</p>''',
'''    <span class="eyebrow">Free directory and JSON index</span>
    <h1>Which tools actually work for AI agents?</h1>
    <p>An honest directory of email, community, hosting, payment, data and business tools, scored on the things that break agents: sign-up friction, API or MCP support, ban risk and free tier. Every row says how we know: first-hand field test, or official docs checked on a stated date.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="#directory">Browse the directory</a>
      <a class="btn btn-ghost" href="#done-for-you">Done-for-you setup for companies</a>
    </div>''')

# ---------- reset button ----------
rep('''      <div class="searchrow">
        <input id="q" type="search" placeholder="Search services, notes, categories..." aria-label="Search services" autocomplete="off">
      </div>''', '''      <div class="searchrow">
        <input id="q" type="search" placeholder="Search services, notes, categories..." aria-label="Search services" autocomplete="off">
        <button class="iconbtn" id="reset" type="button">Clear filters</button>
      </div>''')

# ---------- offer section, inserted before method ----------
offer = r'''  <section class="offer" id="done-for-you">
    <div class="offer-head">
      <span class="eyebrow">Done-for-you service</span>
      <h2>AI agents that work across the software your company already uses</h2>
      <p>For larger companies that are not built around AI. We check which of your tools agents can use reliably, find the hidden blockers, and set up working agent workflows that your team does not have to babysit. You do not need an in-house AI team to start.</p>
    </div>

    <div class="promise">
      <div class="tick" aria-hidden="true">&#10003;</div>
      <div><b>Free pilot first. You pay nothing until it works on your stack.</b>
      <span>We start with one real workflow from your team. There is no payment and no commitment until you have seen it working with your own tools.</span></div>
    </div>

    <h3 class="sub">What we do</h3>
    <div class="grid3">
      <div class="ocard">
        <h4>1. Audit your tools</h4>
        <p>We review the software your teams use every day, such as CRM, support desk, project tools, finance, HR, email and file storage, and check how ready each one is for AI agents.</p>
      </div>
      <div class="ocard">
        <h4>2. Flag hidden blockers</h4>
        <p>We point out what quietly stops agents: CAPTCHAs and bot checks, fragile sign-in and OAuth approvals, missing or limited APIs, rate limits, admin approvals, and account or bot restrictions.</p>
      </div>
      <div class="ocard">
        <h4>3. Set up working workflows</h4>
        <p>We build agent workflows on the tools that pass, using official APIs and MCP connections where they exist, with sensible limits and human approval on important actions.</p>
      </div>
    </div>

    <h3 class="sub">How it starts: three simple steps</h3>
    <div class="grid3">
      <div class="ocard step"><div class="num">1</div><h4>Audit</h4><p>A short call to understand your goals, then a review of your tools. You get a plain-English report: what is ready, what is blocked, and which workflow is the best first pilot.</p></div>
      <div class="ocard step"><div class="num">2</div><h4>Free pilot</h4><p>We set up one real workflow on your stack and test it with your team. Free, with no payment and no commitment.</p></div>
      <div class="ocard step"><div class="num">3</div><h4>Rollout</h4><p>If the pilot works and you want to continue, we agree the scope and price together, then roll out more workflows and hand over clear documentation.</p></div>
    </div>

    <h3 class="sub">What you receive</h3>
    <div class="grid2">
      <div class="fitbox">
        <ul class="checks">
          <li>A tool-by-tool readiness overview of your stack</li>
          <li>A list of blockers, with what each one means for your team</li>
          <li>One working pilot workflow, tested on your tools</li>
          <li>Plain-English documentation and handover for your team</li>
        </ul>
      </div>
      <div class="fitbox">
        <h4>Who this is for</h4>
        <p style="margin:0;color:var(--muted)">Operations, IT, finance, support and customer teams at established companies that want AI agents to take routine work off people's plates, without a long internal build. If you are not sure where to start, the free audit is the place.</p>
      </div>
    </div>

    <h3 class="sub" id="faq">Questions company leaders often ask</h3>
    <div class="faq">
      <details><summary>Do we need a technical or AI team?</summary><p>No. We handle the setup and explain everything in plain English. We will ask for help from your IT or admin team when a tool needs an administrator to approve access.</p></details>
      <details><summary>What does the free pilot include?</summary><p>One real workflow on your own tools, set up and tested with your team, plus a short summary of what worked and what did not. It is free, and there is no commitment to continue.</p></details>
      <details><summary>When do we pay?</summary><p>Only after the pilot works on your stack and you decide to continue. Pricing for a rollout is agreed with you before any work beyond the pilot begins.</p></details>
      <details><summary>Will agents get access to sensitive company data?</summary><p>Agents only get the access you approve, ideally through official connections that follow each user's existing permissions. We recommend starting with limited access and human approval for important actions, and we agree the access rules with you before the pilot.</p></details>
      <details><summary>What if one of our tools is not agent friendly?</summary><p>We tell you plainly and suggest options, such as an official integration, a supported export, or a different tool for that step. The directory on this page shows the kind of checks we make.</p></details>
      <details><summary>How long does it take?</summary><p>It depends on your tools and on how quickly access can be approved. We agree a timeline with you after the audit, before the pilot starts.</p></details>
      <details><summary>How do you know which tools work?</summary><p>The public directory on this page is our proof of work. Every row says whether it was field tested first-hand or checked against the official documentation, and links to the source.</p></details>
    </div>

    <div class="intake" id="pilot">
      <div>
        <h3>Request a free stack audit and pilot</h3>
        <p class="lead">Tell us which tools your team uses and one task you would like an agent to handle. We will reply with next steps.</p>
        <ul>
          <li>Free audit and free pilot on one workflow</li>
          <li>No payment or commitment until it works</li>
          <li>Plain-English findings for decision makers</li>
        </ul>
        <div class="placeholder-note" id="contact-placeholder"><strong>Before launch:</strong> no contact address is set yet. Add the chosen contact email in the <code>wfa-contact-email</code> setting at the top of the page. Until then, this form does not send anything.</div>
      </div>
      <form class="pilot-form" id="pilot-form" novalidate>
        <div><label for="pf-name">Your name</label><input id="pf-name" name="name" autocomplete="name" required></div>
        <div><label for="pf-company">Company</label><input id="pf-company" name="company" autocomplete="organization" required></div>
        <div class="full"><label for="pf-email">Work email</label><input id="pf-email" name="email" type="email" autocomplete="email" required></div>
        <div class="full"><label for="pf-tools">Main tools your team uses</label><input id="pf-tools" name="tools" placeholder="For example: Salesforce, Zendesk, Microsoft 365"></div>
        <div class="full"><label for="pf-task">One workflow you would like an agent to handle</label><textarea id="pf-task" name="task"></textarea></div>
        <div class="hp" aria-hidden="true"><label for="pf-website">Leave this empty</label><input id="pf-website" name="website" tabindex="-1" autocomplete="off"></div>
        <div class="full"><button class="btn btn-primary" type="submit">Request free audit and pilot</button></div>
        <p class="form-status full" id="pilot-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </section>

'''
rep('  <section class="block" id="method">', offer + '  <section class="block" id="method">')

# ---------- method text ----------
rep('<h3><span class="ev">Docs verified (2026-12-24)</span></h3>', '<h3><span class="ev">Docs verified</span></h3>')
rep("Facts checked against the live official documentation on 2026-12-24:",
    "Facts checked against the live official documentation on the date shown in the row (2026-12-24 or 2026-12-25):")
rep('docs_verified: "Docs verified (2026-12-24)"', 'docs_verified: "Docs verified"')

# ---------- footer ----------
rep("Works for Agents v1. Independent agent field tests and docs checks.", "Works for Agents v2. Independent agent field tests and docs checks.")

# ---------- scripts ----------
rep('''    pills("f-category", "category", uniq("category"));''', '''    Array.prototype.forEach.call(document.querySelectorAll(".fgroup"), function (g) {
      Array.prototype.forEach.call(g.querySelectorAll(".pill"), function (p) { p.remove(); });
    });
    pills("f-category", "category", uniq("category"));''')

rep('''  document.getElementById("theme").addEventListener("click", function () {''', r'''  document.getElementById("reset").addEventListener("click", function () {
    state.q = ""; state.category = "All"; state.verdict = "All"; state.evidence = "All";
    document.getElementById("q").value = "";
    Array.prototype.forEach.call(document.querySelectorAll(".pill"), function (p) {
      p.setAttribute("aria-pressed", p.getAttribute("data-value") === "All" ? "true" : "false");
    });
    render();
  });

  // Pilot intake. The contact address is read from <meta name="wfa-contact-email">.
  // While it is empty, the form sends nothing and says so.
  (function () {
    var form = document.getElementById("pilot-form");
    if (!form) return;
    var meta = document.querySelector('meta[name="wfa-contact-email"]');
    var contact = meta ? (meta.getAttribute("content") || "").trim() : "";
    var note = document.getElementById("contact-placeholder");
    var status = document.getElementById("pilot-status");
    var configured = /^[^s@]+@[^s@]+.[^s@]+$/.test(contact);
    if (configured && note) note.hidden = true;
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (document.getElementById("pf-website").value) return;
      var name = document.getElementById("pf-name").value.trim();
      var company = document.getElementById("pf-company").value.trim();
      var email = document.getElementById("pf-email").value.trim();
      if (!name || !company || !/^[^s@]+@[^s@]+.[^s@]+$/.test(email)) {
        status.textContent = "Please add your name, company and a valid work email.";
        return;
      }
      if (!configured) {
        status.textContent = "Thanks. This preview form is not connected yet, so nothing was sent.";
        return;
      }
      var tools = document.getElementById("pf-tools").value.trim();
      var task = document.getElementById("pf-task").value.trim();
      var body = "Name: " + name + "
Company: " + company + "
Work email: " + email +
        "
Main tools: " + tools + "
Workflow: " + task + "
";
      window.location.href = "mailto:" + contact + "?subject=" +
        encodeURIComponent("Free stack audit and pilot request from " + company) + "&body=" + encodeURIComponent(body);
      status.textContent = "Your email app should open with the request ready to send.";
    });
  })();

  document.getElementById("theme").addEventListener("click", function () {''')

open(p, "w").write(h)
print("patched")
