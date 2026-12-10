"""Local Python web app; starts with the standard library on a clean machine."""
import argparse
import html
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse
from engine import ROOT, evaluate
from ai_review import build_review_prompt, run_purdue_review

def escape(value):
    return html.escape(str(value), quote=True)

STYLE = '''
:root{color-scheme:light;--navy:#142b36;--teal:#007f79;--paper:#f4f3ee;--red:#a33626}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--navy);font:16px/1.5 system-ui,sans-serif}
header{padding:26px 5%;background:var(--navy);color:white}header p{max-width:1000px;font-size:14px;color:#d0dfdf}
h1{font-size:34px;letter-spacing:-1px;margin:10px 0}h2{font-size:22px;margin:0 0 12px}h3{font-size:17px}
main{max-width:1280px;margin:auto;padding:28px}a{color:var(--teal)}header a{color:#8ce0d4}
.grid{display:grid;grid-template-columns:310px 1fr;gap:24px}.panel,.card{background:white;border:1px solid #d8dfdc;border-radius:12px;padding:22px}
.metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-bottom:20px}.big{font-size:30px;font-weight:700;margin:5px 0}.label{font-size:12px;text-transform:uppercase;letter-spacing:1px;color:#52666b}
.banner{padding:18px;background:#fcece5;border-left:5px solid var(--red);margin-bottom:20px}.good{color:var(--teal)}.bad{color:var(--red)}
label{display:block;font-size:14px;margin:15px 0 5px}input[type=number],select{width:100%;padding:9px;border:1px solid #b7c6c5;border-radius:5px;font-size:15px}
button{padding:12px 18px;background:var(--teal);color:white;border:0;border-radius:5px;font-size:15px;cursor:pointer;margin-top:18px}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{text-align:left;border-bottom:1px solid #e1e7e3;padding:10px 8px}th{color:#51636a;font-size:12px;text-transform:uppercase}
.flow{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:18px 0}.node{padding:16px;background:#e4f2ed;border:1px solid #b9d7cd;border-radius:8px;flex:1;font-size:14px}
.muted{font-size:13px;color:#5f7075}details{margin-top:18px}pre{white-space:pre-wrap;word-break:break-word;font-size:12px;background:#eff3f1;padding:14px;max-height:400px;overflow:auto}
.bar{height:24px;display:flex;overflow:hidden;border-radius:4px;margin:12px 0}.sgov{background:#007f79;color:white;text-align:center}.vt{background:#809ba3;color:white;text-align:center}
footer{font-size:13px;margin-top:28px;color:#56686e}@media(max-width:850px){.grid{grid-template-columns:1fr}.metrics{grid-template-columns:1fr}main{padding:16px}h1{font-size:27px}}
'''

def render(params=None, message=''):
    params = params or {}
    overrides = {}
    mapping = {'price':float, 'capex_shift':float, 'scenario_loss_budget':float, 'annual_cost_bps':float}
    for key, convert in mapping.items():
        if key in params:
            overrides[key] = convert(params[key][0])
    if 'shared_input_available' in params:
        overrides['shared_input_available'] = params['shared_input_available'][0] == 'true'
    r = evaluate(overrides)
    c = r['config']
    v = r['values_per_share']
    owner_path = ROOT/'evidence/owner_decision.json'
    adopted = owner_path.exists() and json.loads(owner_path.read_text(encoding='utf-8')).get('ownership_confirmed') is True
    owner_text = 'The analysis and the decision are mine; education, not investment advice.' if adopted else 'Sam must review and adopt the analysis and decision. Education, not investment advice.'
    gates = ''.join(f'<tr><td>{escape(k.replace("_"," "))}</td><td class="{"good" if ok else "bad"}">{"PASS" if ok else "WITHHOLD"}</td></tr>' for k,ok in r['gates'].items())
    selected = lambda x: 'selected' if str(x).lower() == str(c['shared_input_available']).lower() else ''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Intel × Meridian | Committee Desk</title><style>{STYLE}</style></head><body>
<header><div class="label" style="color:#8ce0d4">FIN439 · Integrated capstone · Review draft</div><h1>Intel × Meridian Committee Desk</h1>
<p><strong>AI announcement:</strong> OpenAI Codex assisted implementation, checks and drafting; Purdue GenAI Studio is the configured in-system evidence reviewer. {escape(owner_text)}</p>
<p>Historical research review: October 22, 2026 · Price: October 19 · ETF sample ends September 30 · Prepared December 9, 2026</p></header>
<main>{f'<div class="banner">{escape(message)}</div>' if message else ''}<div class="grid"><aside class="panel"><h2>Challenge the inputs</h2><p class="muted">Exploration updates the app only. It does not overwrite frozen evidence or count as a Locked Changed-Input Record.</p>
<form method="get"><label for="price">INTC comparison price · USD/share</label><input id="price" name="price" type="number" min="0.01" max="10000" step="0.01" value="{r['price']}">
<label for="capex">Additional annual capex / revenue · decimal</label><input id="capex" name="capex_shift" type="number" min="0" max="0.15" step="0.01" value="{c.get('capex_shift',0)}">
<label for="budget">Endpoint loss budget · portfolio fraction</label><input id="budget" name="scenario_loss_budget" type="number" min="0" max="0.05" step="0.001" value="{c['scenario_loss_budget']}">
<label for="cost">Additional annual cost assumption · bp</label><input id="cost" name="annual_cost_bps" type="number" min="0" max="1000" step="5" value="{c['annual_cost_bps']}">
<label for="data">Shared price input available?</label><select id="data" name="shared_input_available"><option value="true" {selected(True)}>Available</option><option value="false" {selected(False)}>Missing — stop admission</option></select><button type="submit">Recalculate decision</button></form>
<p><a href="/">Reset frozen case</a> · <a href="/api/result">Current JSON baseline</a></p><h3>Committee boundary</h3><p class="muted">Policy proposals: 2% satellite ceiling; 0.50% portfolio endpoint-loss budget; 20% margin of safety. Single-stock amendment and execution evidence remain unapproved.</p></aside>
<section><div class="banner"><strong>{escape(r['action'])}</strong><br>Committee ask: {escape(r['committee_ask'])}<br><span class="muted">Valuation is the primary rejection reason at the frozen price; policy and evidence gates add safeguards. {escape(r['refresh_status'])}</span></div>
<div class="metrics"><div class="card"><div class="label">Base DCF · USD/share</div><div class="big">${v['base']:.2f}</div><div class="muted">Low ${v['low']:.2f} / High ${v['high']:.2f}</div></div>
<div class="card"><div class="label">Conditional weight ceiling</div><div class="big">{r['maximum_conditional_weight']:.2%}</div><div class="muted">Before evidence and mandate gates</div></div>
<div class="card"><div class="label">Admitted Intel capital</div><div class="big">${r['admitted_usd']:,.0f}</div><div class="muted">{r['admitted_weight']:.2%} of $100m; live use deferred</div></div></div>
<div class="panel"><h2>One connected decision</h2><div class="flow"><div class="node"><strong>Corporate finance</strong><br>FCFF → equity value<br>Low case ${v['low']:.2f}</div><span>→</span><div class="node"><strong>Shared interface</strong><br>Price ${r['price']:.2f}<br>Endpoint loss {r['scenario_loss_fraction']:.2%}</div><span>→</span><div class="node"><strong>Investment control</strong><br>Loss budget ÷ loss<br>Cap {r['maximum_conditional_weight']:.4%}</div></div>
<p>Entry review threshold: <strong>${r['entry_review_threshold']:.2f}</strong>. A lower price alone cannot satisfy execution evidence or obtain universe/policy approval.</p>
<p>Comparison price is <strong>{r['price']/v['base']:.2f}× base</strong> and <strong>{r['price']/v['high']:.2f}× high</strong>. These are model comparisons, not guaranteed losses. The frozen reverse DCF needs a 79.7% terminal EBIT margin versus its 50% gross margin while retaining 3% growth and 12% terminal ROIC; no feasible margin-only explanation is established.</p>
<table><thead><tr><th>Admission gate</th><th>Result</th></tr></thead><tbody>{gates}</tbody></table>
<h3>Current retained ETF mix</h3><div class="bar"><div class="sgov" style="width:65%">65% SGOV</div><div class="vt" style="width:35%">35% VT</div></div><p class="muted">Retaining the frozen research baseline does not approve it for live investment.</p>
<p>Meridian historical arithmetic estimate: <strong>{r['meridian_gross_arithmetic_estimate']:.2%}</strong> gross; <strong>{r['meridian_after_assumed_cost']:.2%}</strong> after assumed costs; planning hurdle <strong>6.50%</strong>.</p>
<p class="muted">{escape(r['combined_return_reason'])} The endpoint stress is not VaR, a guaranteed maximum loss or the mandate's unresolved S9 rule: no calendar-year loss greater than 10%, with measurement and breach response unspecified. A total loss of a stock can cost its full portfolio weight.</p></div>
<div class="panel" style="margin-top:20px"><h2>AI evidence challenge</h2><p>The model interprets tensions between the original mandate, valuation narrative and proposed policy. Code checks exact citations and schema. Sam must independently verify the interpretation; no model can approve capital.</p><p><strong>{escape(r['ai_review_status'])}</strong></p>
<form method="post" action="/ai-review"><button type="submit">Run Purdue evidence review</button></form><p class="muted">Uses GENAI_API_KEY in the server environment. Sends only the bundled source excerpts. Missing credentials withhold the review.</p>
<details><summary>Inspect the exact prompt</summary><pre>{escape(build_review_prompt())}</pre></details></div>
<details><summary>Inspect complete numerical output</summary><pre>{escape(json.dumps(r, indent=2))}</pre></details>
</section></div><footer>Stop or rebuild on missing inputs, stale prices, a currency/unit mismatch, source revisions, capex above the supported path, mandate changes or a materially different AI interpretation. Final delivery still needs genuine human precommit evidence, reviewed AI output, videos and published links.</footer></main></body></html>'''

class Handler(BaseHTTPRequestHandler):
    def respond(self, body, status=200, content_type='text/html; charset=utf-8'):
        data = body.encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('X-Content-Type-Options','nosniff')
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        try:
            if url.path == '/health':
                self.respond('ok', content_type='text/plain')
            elif url.path == '/api/result':
                self.respond(json.dumps(evaluate()), content_type='application/json')
            elif url.path == '/':
                self.respond(render(parse_qs(url.query)))
            else:
                self.respond('Not found',404,'text/plain')
        except (ValueError, TypeError, KeyError, OverflowError) as error:
            self.respond('<h1>Input withheld</h1><p>'+escape(error)+'</p><a href="/">Reset case</a>',400)

    def do_POST(self):
        # Local-only interactive workflow; reject cross-origin browser submissions.
        origin = self.headers.get('Origin')
        host = self.headers.get('Host')
        if origin and origin != 'http://'+str(host):
            self.respond('Origin rejected',403,'text/plain')
            return
        if self.path != '/ai-review':
            self.respond('Not found',404,'text/plain')
            return
        path, record = run_purdue_review()
        self.respond(render(message=f"{record['status']}. Saved {path.relative_to(ROOT)}. Independent review remains required."))

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--port',type=int,default=8520)
    args = p.parse_args()
    server = ThreadingHTTPServer(('127.0.0.1',args.port), Handler)
    print(f'Committee Desk: http://127.0.0.1:{server.server_port}', flush=True)
    server.serve_forever()

if __name__ == '__main__':
    main()
