"""Build index.html and data.csv from data.json. Run: python3 build.py"""
import csv
import html
import json
from urllib.parse import urlparse

d = json.load(open("data.json"))
M = d["methods"]
LBL = d["method_labels"]
SHORT = {"credit": "Credit", "debit": "Debit", "prepaid": "Prepaid", "paypal": "PayPal",
         "crypto": "Crypto", "bank": "Bank", "wallets": "Wallets"}
MARK = {"yes": ("Yes", "y"), "no": ("No", "n"), "partial": ("Limited", "p"), "unknown": ("Not stated", "u")}
esc = html.escape


def host(u):
    return urlparse(u).netloc.replace("www.", "")


def count(m, v):
    return sum(1 for s in d["services"] if s[m] == v)


rows = []
for s in d["services"]:
    cells = "".join(
        f'<td class="{MARK[s[m]][1]}" data-m="{m}" data-v="{s[m]}">{MARK[s[m]][0]}</td>' for m in M)
    srcs = f'<a href="{esc(s["source"])}" rel="nofollow noopener">{esc(host(s["source"]))}</a>'
    if s.get("source2"):
        srcs += f', <a href="{esc(s["source2"])}" rel="nofollow noopener">{esc(host(s["source2"]))}</a>'
    extra = f' {esc(s["workaround"])}' if s.get("workaround") else ""
    rows.append(
        f'<tr id="{s["id"]}"><th scope="row"><a href="#{s["id"]}">{esc(s["name"])}</a>'
        f'<span class="cat">{esc(s["category"])}</span></th>{cells}'
        f'<td class="note">{esc(s["note"])}{extra}<span class="src">Source: {srcs}</span></td></tr>')

heads = "".join(f'<th scope="col" title="{esc(LBL[m])}">{SHORT[m]}</th>' for m in M)
filters = "".join(f'<button type="button" data-f="{m}">{SHORT[m]}</button>' for m in M)

no_prepaid = [s["name"] for s in d["services"] if s["prepaid"] == "no"]
paypal_yes = [s["name"] for s in d["services"] if s["paypal"] in ("yes", "partial")]
crypto_yes = [s["name"] for s in d["services"] if s["crypto"] in ("yes", "partial")]
n = len(d["services"])

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Can I Pay: which payment methods AI APIs and dev tools accept</title>
<meta name="description" content="Can I Pay lists which payment methods {n} AI APIs, AI tools and developer hosts accept: credit, debit and prepaid cards, PayPal, crypto, bank and local wallets. Every row links its source. Checked {d['checked']}.">
<link rel="canonical" href="https://canipay.github.io/">
<meta name="jam-challenge" content="jam-b7dbfc1cc4">
<style>
:root{{--bg:#fbfaf7;--fg:#1d1c1a;--mut:#6b675f;--line:#e4e0d8;--y:#e3f1e1;--yt:#1f5a22;--n:#f7e4e1;--nt:#8a2318;--p:#f6eed6;--pt:#6f5206;--u:#f0efec;--ut:#6b675f}}
*{{box-sizing:border-box}}
body{{margin:0;font:16px/1.5 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--bg);color:var(--fg)}}
main{{max-width:1180px;margin:0 auto;padding:40px 20px 64px}}
h1{{font-size:34px;line-height:1.15;margin:0 0 10px;letter-spacing:-.01em}}
.lead{{font-size:18px;max-width:720px;margin:0 0 6px}}
.meta{{color:var(--mut);font-size:14px;margin:0 0 28px}}
.facts{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 28px;padding:0;list-style:none}}
.facts li{{border:1px solid var(--line);border-radius:8px;padding:14px 16px;background:#fff}}
.facts b{{display:block;font-size:15px}}
.facts span{{color:var(--mut);font-size:14px}}
.bar{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 12px;font-size:14px}}
.bar button{{font:inherit;border:1px solid var(--line);background:#fff;border-radius:999px;padding:5px 12px;cursor:pointer}}
.bar button[aria-pressed=true]{{background:var(--fg);color:#fff;border-color:var(--fg)}}
.wrap{{overflow-x:auto;border:1px solid var(--line);border-radius:8px;background:#fff}}
table{{border-collapse:collapse;width:100%;font-size:14px}}
th,td{{padding:10px 10px;border-bottom:1px solid var(--line);vertical-align:top;text-align:left}}
thead th{{position:sticky;top:0;background:#fff;font-weight:600;white-space:nowrap}}
tbody th{{min-width:170px}}
tbody th a{{color:inherit;text-decoration:none;font-weight:600}}
.cat{{display:block;color:var(--mut);font-weight:400;font-size:13px}}
td.y,td.n,td.p,td.u{{white-space:nowrap;font-weight:600;font-size:13px}}
td.y{{background:var(--y);color:var(--yt)}} td.n{{background:var(--n);color:var(--nt)}}
td.p{{background:var(--p);color:var(--pt)}} td.u{{background:var(--u);color:var(--ut);font-weight:400}}
td.note{{min-width:320px;color:#33312d}}
.src{{display:block;margin-top:4px;color:var(--mut);font-size:13px}}
.src a{{color:var(--mut)}}
tr.hide{{display:none}}
:target{{outline:2px solid var(--fg);outline-offset:-2px}}
h2{{font-size:22px;margin:40px 0 10px}}
section p,section li{{max-width:760px}}
footer{{margin-top:48px;color:var(--mut);font-size:14px}}
a{{color:#1d4ed8}}
</style>
</head>
<body>
<main>
<h1>Can I Pay</h1>
<p class="lead">Can I Pay shows which payment methods {n} AI APIs, AI tools and developer hosts accept, so you know before checkout whether your card, PayPal, crypto or local wallet will work.</p>
<p class="meta">Every row links the service's own billing docs or staff answer. Last checked {d['checked']}. Open data: <a href="data.json">data.json</a>, <a href="data.csv">data.csv</a>.</p>

<ul class="facts">
<li><b>Prepaid cards refused</b><span>{esc(', '.join(no_prepaid))}</span></li>
<li><b>PayPal accepted (some with limits)</b><span>{esc(', '.join(paypal_yes))}</span></li>
<li><b>Crypto accepted (some with limits)</b><span>{esc(', '.join(crypto_yes))}</span></li>
</ul>

<div class="bar" role="group" aria-label="Show services that accept">Show services that accept: {filters}<button type="button" data-f="">All</button></div>
<div class="wrap">
<table>
<thead><tr><th scope="col">Service</th>{heads}<th scope="col">What the source says</th></tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody>
</table>
</div>
<p class="meta">Yes = accepted. Limited = accepted with conditions in the note. Not stated = the source doesn't say; we don't guess.</p>

<section>
<h2>Common questions</h2>
<h3>Which AI APIs accept PayPal?</h3>
<p>DeepSeek's API takes PayPal for top-ups. OpenAI's API does not, and OpenRouter lists PayPal as in progress. For hosting, GitHub, Cloudflare, Vultr and DigitalOcean take PayPal; Hetzner takes it as a manual payment.</p>
<h3>Can I pay for the OpenAI API with a prepaid card?</h3>
<p>No. OpenAI's help center says API credits take only standard credit or debit cards, and prepaid cards are refused.</p>
<h3>Which AI and dev services take crypto?</h3>
<p>OpenRouter takes USDC. Vultr takes crypto through BitPay (BTC, ETH, USDC and more), and DigitalOcean lets you save a crypto wallet. OpenAI, Railway, Vercel, GitHub and Hetzner list no crypto option.</p>
<h3>I only have a prepaid card. Which hosts still work?</h3>
<p>Fly.io lets a prepaid card buy prepaid credits, though not be the saved card. DigitalOcean suggests adding the prepaid card to PayPal and paying through PayPal. Claude's Team plan accepts prepaid cards.</p>
</section>

<section>
<h2>How this is checked</h2>
<p>Each row comes from the service's own docs, help center or a staff reply, linked in the row. Where the source is silent we write "Not stated" instead of guessing. Found something out of date? <a href="https://github.com/canipay/canipay.github.io">Open an issue or pull request</a> with the link.</p>
</section>

<footer>Can I Pay is an independent open-data project. It is not affiliated with any service listed and has no paid placements.</footer>
</main>
<script>
(function(){{var b=document.querySelectorAll('.bar button'),r=document.querySelectorAll('tbody tr');
b.forEach(function(x){{x.addEventListener('click',function(){{var f=x.dataset.f;
b.forEach(function(y){{y.setAttribute('aria-pressed',y===x&&f?'true':'false')}});
r.forEach(function(t){{if(!f){{t.classList.remove('hide');return}}var c=t.querySelector('td[data-m="'+f+'"]');
t.classList.toggle('hide',!(c&&(c.dataset.v==='yes'||c.dataset.v==='partial')))}})}})}})}})();
</script>
</body>
</html>
"""
open("index.html", "w").write(page)

with open("data.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "name", "category", *M, "note", "source", "source2", "checked"])
    for s in d["services"]:
        w.writerow([s["id"], s["name"], s["category"], *[s[m] for m in M], s["note"],
                    s["source"], s.get("source2", ""), d["checked"]])
print("built", n, "rows")
