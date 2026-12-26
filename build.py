"""Build the Can I Pay site from data.json.

Writes: index.html, one folder per buyer question (index.html in each), data.csv,
sitemap.xml, robots.txt and llms.txt. Run: python3 build.py
"""
import csv
import html
import json
import os
from urllib.parse import urlparse

SITE = "https://canipay.github.io"
JAM_TAG = '<meta name="jam-challenge" content="jam-b7dbfc1cc4">\n<meta name="google-site-verification" content="r4knIhEEIJ-4natqRd5o1KOOY9Xxji0tj-V6KaABQ0g">'
LICENSE_URL = "https://creativecommons.org/licenses/by/4.0/"
MAINTAINER = ("@heist_celo", "https://x.com/heist_celo")

d = json.load(open("data.json"))
SV = d["services"]
BY = {s["id"]: s for s in SV}
M = d["methods"]
LBL = d["method_labels"]
CHECKED = d["checked"]
N = len(SV)
SHORT = {"credit": "Credit", "debit": "Debit", "prepaid": "Prepaid", "paypal": "PayPal",
         "crypto": "Crypto", "bank": "Bank", "wallets": "Wallets"}
MARK = {"yes": ("Yes", "y"), "no": ("No", "n"), "partial": ("Limited", "p"), "unknown": ("Not stated", "u")}
esc = html.escape


def host(u):
    return urlparse(u).netloc.replace("www.", "")


def ok(s, m):
    return s[m] in ("yes", "partial")


def names(rows):
    n = [s["name"] for s in rows]
    return n[0] if len(n) == 1 else ", ".join(n[:-1]) + " and " + n[-1]


CSS = """:root{--bg:#fbfaf7;--fg:#1d1c1a;--mut:#6b675f;--line:#e4e0d8;--y:#e3f1e1;--yt:#1f5a22;--n:#f7e4e1;--nt:#8a2318;--p:#f6eed6;--pt:#6f5206;--u:#f0efec;--ut:#6b675f}
*{box-sizing:border-box}
body{margin:0;font:16px/1.5 ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--bg);color:var(--fg)}
main{max-width:1180px;margin:0 auto;padding:40px 20px 64px}
nav.crumb{font-size:14px;margin:0 0 18px}
h1{font-size:34px;line-height:1.15;margin:0 0 10px;letter-spacing:-.01em}
.lead{font-size:18px;max-width:760px;margin:0 0 6px}
.meta{color:var(--mut);font-size:14px;margin:0 0 28px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:0 0 28px;padding:0;list-style:none}
.facts li{border:1px solid var(--line);border-radius:8px;padding:14px 16px;background:#fff}
.facts b{display:block;font-size:15px}
.facts span{color:var(--mut);font-size:14px}
.bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 12px;font-size:14px}
.bar button{font:inherit;border:1px solid var(--line);background:#fff;border-radius:999px;padding:5px 12px;cursor:pointer}
.bar button[aria-pressed=true]{background:var(--fg);color:#fff;border-color:var(--fg)}
.wrap{overflow-x:auto;border:1px solid var(--line);border-radius:8px;background:#fff}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{padding:10px;border-bottom:1px solid var(--line);vertical-align:top;text-align:left}
thead th{position:sticky;top:0;background:#fff;font-weight:600;white-space:nowrap}
tbody th{min-width:170px}
tbody th a{color:inherit;text-decoration:none;font-weight:600}
.cat{display:block;color:var(--mut);font-weight:400;font-size:13px}
td.y,td.n,td.p,td.u{white-space:nowrap;font-weight:600;font-size:13px}
td.y{background:var(--y);color:var(--yt)} td.n{background:var(--n);color:var(--nt)}
td.p{background:var(--p);color:var(--pt)} td.u{background:var(--u);color:var(--ut);font-weight:400}
td.note{min-width:320px;color:#33312d}
.src{display:block;margin-top:4px;color:var(--mut);font-size:13px}
.src a{color:var(--mut)}
.tag{display:inline-block;font-size:12px;border:1px solid var(--line);border-radius:4px;padding:0 5px;margin-left:4px;color:var(--mut)}
tr.hide{display:none}
:target{outline:2px solid var(--fg);outline-offset:-2px}
h2{font-size:22px;margin:40px 0 10px}
h3{font-size:17px;margin:22px 0 6px}
section p,section li{max-width:760px}
ul.qs{padding-left:20px}
footer{margin-top:48px;color:var(--mut);font-size:14px}
a{color:#1d4ed8}"""


def head(title, desc, path, ld):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{path}">
{JAM_TAG}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<main>
"""


FOOT = f"""<footer>Can I Pay is an independent, free open-data project, maintained by <a href="{MAINTAINER[1]}">{MAINTAINER[0]}</a>. It is not affiliated with any service listed and has no paid placements. Data licensed <a href="{LICENSE_URL}">CC BY 4.0</a>. <a href="https://github.com/canipay/canipay.github.io">Source and corrections on GitHub</a>.</footer>
</main>
</body>
</html>
"""


def row(s, prefix=""):
    cells = "".join(
        f'<td class="{MARK[s[m]][1]}" data-m="{m}" data-v="{s[m]}">{MARK[s[m]][0]}</td>' for m in M)
    srcs = f'<a href="{esc(s["source"])}" rel="nofollow noopener">{esc(host(s["source"]))}</a>'
    if s.get("source2"):
        srcs += f', <a href="{esc(s["source2"])}" rel="nofollow noopener">{esc(host(s["source2"]))}</a>'
    if s.get("source3"):
        srcs += f', <a href="{esc(s["source3"])}" rel="nofollow noopener">{esc(host(s["source3"]))}</a>'
    extra = f' {esc(s["workaround"])}' if s.get("workaround") else ""
    comm = '<span class="tag">community-reported</span>' if s.get("community") else ""
    return (f'<tr id="{s["id"]}"><th scope="row"><a href="{prefix}#{s["id"]}">{esc(s["name"])}</a>'
            f'<span class="cat">{esc(s["category"])}</span></th>{cells}'
            f'<td class="note">{esc(s["note"])}{extra}{comm}<span class="src">Source: {srcs}. Checked {s.get("checked", CHECKED)}.</span></td></tr>')


def table(rows, prefix=""):
    heads = "".join(f'<th scope="col" title="{esc(LBL[m])}">{SHORT[m]}</th>' for m in M)
    body = "\n".join(row(s, prefix) for s in rows)
    return (f'<div class="wrap"><table><thead><tr><th scope="col">Service</th>{heads}'
            f'<th scope="col">What the source says</th></tr></thead><tbody>\n{body}\n</tbody></table></div>'
            '<p class="meta">Yes = accepted. Limited = accepted with conditions in the note. '
            'Not stated = the source doesn\'t say; we don\'t guess.</p>')


# ---------- question pages ----------
paypal = [s for s in SV if ok(s, "paypal")]
crypto = [s for s in SV if ok(s, "crypto")]
prepaid_no = [s for s in SV if s["prepaid"] == "no"]
prepaid_ok = [s for s in SV if ok(s, "prepaid")]
nocard_ai = [BY[i] for i in ("deepseek", "openrouter", "google-cloud", "aws-india")]

PAGES = [
    {
        "slug": "openai-api",
        "q": "Can I pay for the OpenAI API without a credit card?",
        "a": ("Yes, with a standard bank-issued debit card, according to Can I Pay's check of OpenAI's help center. "
              "The OpenAI API refuses prepaid cards and lists no PayPal or crypto option, so without a regular card you need a "
              "different API: DeepSeek takes PayPal, Alipay and WeChat Pay, and OpenRouter takes Alipay and USDC."),
        "rows": [BY["openai-api"]] + [BY["deepseek"], BY["openrouter"]],
        "extra": ("<h2>If your card is declined</h2><ul><li><b>It's a prepaid card:</b> it won't work for OpenAI API credits. "
                  "A bank-issued, non-prepaid debit card is the usual route.</li><li><b>It's a regular card:</b> ask your bank to "
                  "allow international online payments, then try once more. Purchases also only work from OpenAI's supported countries.</li></ul>"),
        "who": "Developers outside the US, or anyone with only a prepaid card, checking before they buy OpenAI API credits.",
    },
    {
        "slug": "paypal",
        "q": "Which AI APIs and developer hosts accept PayPal?",
        "a": (f"Can I Pay found {len(paypal)} of {N} services that accept PayPal: {names(paypal)}. "
              "The OpenAI API does not, and OpenRouter lists PayPal as in progress. Some accept it only with limits, such as a one-time or manual payment; the table shows each condition."),
        "rows": paypal + [BY["openai-api"], BY["openrouter"]],
        "who": "Developers who don't have a card that works abroad, or who prefer to pay through PayPal.",
    },
    {
        "slug": "crypto",
        "q": "Which developer tools and AI APIs accept crypto?",
        "a": (f"Can I Pay checked {N} AI APIs, AI tools and developer hosts and found {len(crypto)} that take crypto: {names(crypto)}. All of them also take credit cards. "
              "Cloudflare and OpenRouter take USDC. Vultr takes BTC, ETH, USDC and more, but only after a first payment by card or PayPal. DigitalOcean takes stablecoins for some customers. "
              "For GPUs, RunPod takes crypto after an identity check, Vast.ai uses BitPay and Crypto.com, SaladCloud takes USDC, USDT and RENDER on Solana, and Lium takes crypto by invoice or TAO."),
        "rows": crypto + [BY["openai-api"], BY["github"], BY["hetzner"], BY["netlify"]],
        "extra": ("<h2>Do you still need a card?</h2><p>Often, yes. Taking crypto once is not the same as taking it every month.</p><ul>"
                  "<li><b>Cloudflare:</b> no card needed. One signed approval covers later renewals and usage charges in USDC, on Base or Polygon.</li>"
                  "<li><b>RunPod, Vast.ai, SaladCloud and Lium:</b> crypto works for manual top-ups. Automatic top-ups need a saved card.</li>"
                  "<li><b>Vultr:</b> crypto deposits are manual, and the account must first be funded by card or PayPal.</li>"
                  "<li><b>DigitalOcean:</b> you can save a crypto wallet, but not in every location. Setup charges $25, which becomes account credit.</li>"
                  "<li><b>OpenRouter:</b> we found nothing on automatic crypto top-ups in its FAQ.</li></ul>"
                  "<h2>Before you send funds</h2><p>OpenRouter and Vultr say crypto payments are not refundable. SaladCloud supports the Solflare wallet but not Phantom yet. Lium wants payment from your own wallet, not an exchange. "
                  "OpenAI, Railway, GitHub, Hetzner and Netlify take cards but list no crypto option.</p>"),
        "who": "Developers and teams who want to pay by crypto now and keep a card as backup, or the other way round.",
    },
    {
        "slug": "prepaid-card",
        "q": "I only have a prepaid card. Which AI APIs and hosts will take it?",
        "a": (f"Can I Pay found that {names(prepaid_no)} refuse prepaid cards. "
              "Claude's Team plan accepts prepaid cards. RunPod takes them for deposits of at least $100. Fly.io lets a prepaid card buy credits but not be the saved card, "
              "and Cloudflare says gift and prepayment cards may be refused. DigitalOcean suggests adding the prepaid card to PayPal and paying through PayPal."),
        "rows": prepaid_no + prepaid_ok,
        "who": "Students and developers without a credit card, or with a virtual card that the issuer classes as prepaid.",
    },
    {
        "slug": "cursor",
        "q": "How can I pay for Cursor?",
        "a": ("According to Can I Pay's check of the docs, new Cursor plans bill through The X Subscription, which takes cards, Apple Pay, Google Pay, Link and Alipay. "
              "Some methods only appear in certain countries. Legacy plans bought on cursor.com still bill through Stripe, and App Store or Google Play purchases are billed by Apple or Google."),
        "rows": [BY["cursor"], BY["github"]],
        "who": "Developers whose card fails at Cursor checkout, or who want to pay with Alipay or a phone wallet.",
    },
    {
        "slug": "vercel",
        "q": "Vercel declined my card. What are my options?",
        "a": ("According to Can I Pay's check of Vercel's billing docs, the Pro plan takes credit or debit cards only: prepaid cards, gift cards and some virtual cards are refused, and there is no PayPal. "
              "If your card won't work, hosts with other routes include Cloudflare (PayPal, Apple Pay, Google Pay), Fly.io (prepaid cards can buy credits), "
              "DigitalOcean (PayPal and crypto wallets) and Vultr (PayPal, crypto and Alipay)."),
        "rows": [BY["vercel"], BY["cloudflare"], BY["fly"], BY["digitalocean"], BY["vultr"]],
        "who": "Developers in countries where international cards are often declined, such as Nigeria, India or Pakistan.",
    },
    {
        "slug": "claude-api",
        "q": "How can I pay for the Claude API?",
        "a": ("According to Can I Pay's check of Anthropic's help center, Claude API usage is paid with prepaid credits bought by card in the Claude Console, "
              "and monthly invoicing is only available through Anthropic sales. Anthropic's API billing page doesn't say whether debit, prepaid cards, PayPal or crypto work. "
              "Claude's Team plan is different: it takes credit, debit and prepaid cards, but not ACH bank transfers. OpenRouter, which also serves Claude models, takes Alipay and USDC."),
        "rows": [BY["anthropic-api"], BY["claude-team"], BY["openrouter"]],
        "who": "Developers buying Claude API credits for the first time, or whose card was declined in the Claude Console.",
    },
    {
        "slug": "deepseek-api",
        "q": "How can I pay for the DeepSeek API?",
        "a": ("According to Can I Pay's check of DeepSeek's FAQ, DeepSeek API balances are topped up online with PayPal, a bank card, Alipay or WeChat Pay. "
              "The options shown can depend on your account's region, and DeepSeek lists no crypto option. That makes it one of the few AI APIs you can pay for without a card."),
        "rows": [BY["deepseek"], BY["openrouter"], BY["openai-api"]],
        "who": "Developers who want PayPal, Alipay or WeChat Pay instead of a card for an AI API.",
    },
    {
        "slug": "openrouter",
        "q": "How can I pay for OpenRouter?",
        "a": ("According to Can I Pay's check of OpenRouter's support page, OpenRouter takes major credit cards, Alipay and USDC. "
              "Crypto purchases can carry an extra processing fee, USDC is the only coin that page lists, and PayPal is listed as in progress, so it isn't available yet. "
              "AI agents have a separate route, checked on 23 December 2026: OpenRouter's docs let an agent buy credits with OUSD (Open USD) or, when offered, USDC.e (bridged USDC), both dollar stablecoins on the Tempo blockchain. "
              "The minimum is $5 of credits plus a fee, 5% by default. The account needs credit purchases enabled and a billing management key from its owner."),
        "rows": [BY["openrouter"], BY["deepseek"]],
        "who": "Developers who want one balance for many AI models and need a non-card route such as Alipay or USDC.",
    },
    {
        "slug": "runpod",
        "q": "How can I pay for RunPod?",
        "a": ("According to Can I Pay's check of RunPod's billing docs, RunPod takes cards through Stripe and crypto through integrated processors after KYC. "
              "Prepaid cards should deposit at least $100 per transaction, and business invoicing over $5,000 can be paid by ACH, wire or card. Auto-pay needs a card."),
        "rows": [BY["runpod"], BY["vast-ai"], BY["salad"]],
        "who": "Developers renting GPUs who want to pay with crypto or a prepaid card.",
    },
    {
        "slug": "github",
        "q": "How can I pay for GitHub Copilot or GitHub Pro?",
        "a": ("According to Can I Pay's check of GitHub's docs, personal and unmanaged GitHub accounts pay by credit card or PayPal. "
              "Prepaid cards (credit or debit) are not accepted, GitHub lists no crypto option, and invoice or ACH billing is only for managed accounts."),
        "rows": [BY["github"], BY["cursor"], BY["windsurf"]],
        "who": "Developers paying for Copilot or GitHub Pro whose card is prepaid or keeps getting declined.",
    },
    {
        "slug": "upi-india",
        "q": "Which AI and cloud services accept UPI in India?",
        "a": ("Can I Pay found four services that list UPI for Indian customers: Google Cloud (paying in INR), AWS India accounts (for invoices, alongside netbanking and RuPay cards), "
              "Microsoft Azure (pay-as-you-go accounts, alongside NetBanking) and ElevenLabs. Hugging Face doesn't accept credit cards issued in India yet."),
        "rows": [BY["google-cloud"], BY["aws-india"], BY["azure"], BY["elevenlabs"], BY["huggingface"]],
        "who": "Developers in India whose card is blocked for international payments, or who would rather pay by UPI.",
    },
    {
        "slug": "without-credit-card",
        "q": "Which AI APIs can I pay for without a credit card?",
        "a": ("Can I Pay found several AI APIs and GPU clouds with a non-card route: DeepSeek takes PayPal, Alipay and WeChat Pay; OpenRouter takes Alipay and USDC; "
              "Groq takes US bank accounts and SEPA direct debit; xAI takes bank transfer for prepaid credits; and RunPod, Vast.ai, SaladCloud and Lium take crypto. "
              "The OpenAI API takes a regular bank debit card, but not prepaid cards, PayPal or crypto."),
        "rows": [BY["deepseek"], BY["openrouter"], BY["groq"], BY["xai-api"], BY["runpod"], BY["vast-ai"], BY["salad"], BY["lium"], BY["openai-api"]],
        "who": "Students and developers without a credit card, or whose card is refused abroad.",
    },
    {
        "slug": "gpu-clouds",
        "q": "Which GPU clouds accept crypto or prepaid cards?",
        "a": ("Can I Pay found that RunPod takes crypto after KYC and prepaid cards for deposits of $100 or more, Vast.ai takes crypto through BitPay and Crypto.com, "
              "SaladCloud takes USDC, USDT and RENDER on Solana, and Lium takes crypto by invoice or TAO. Lambda only accepts major credit cards, refuses debit and prepaid cards, and places a $10 pre-authorization to check the card. "
              "In all four crypto clouds, automatic top-ups still need a card."),
        "rows": [BY["runpod"], BY["vast-ai"], BY["salad"], BY["lium"], BY["lambda"]],
        "who": "Developers renting GPUs who don't want to, or can't, use a credit card.",
    },
]


# ---------- comparison-site pages ----------
OTHERS = [
    ("payatlas", "PayAtlas", "https://payatlas.com/",
     "a directory of payment service providers, listing about 1,426 companies across 214 countries, built mainly for merchants looking for a payment partner"),
    ("mypayadvisor", "myPayAdvisor", "https://mypayadvisor.com/",
     "a payment processor comparison site for merchants that compares providers such as Stripe, Square, Helcim and PayPal on effective rate, funding speed and contract terms"),
    ("aboutpayments", "aboutPayments", "https://aboutpayments.com/",
     "a site that helps businesses pick a payment service provider for webshops, stores or restaurants, with a free Provider Selector over 100+ providers"),
    ("comparepsp", "ComparePSP", "https://comparepsp.com/",
     "a comparison site for payment service providers and gateways (50+ providers such as Stripe, PayPal and Adyen) for businesses choosing how to accept payments"),
    ("bestsendrate", "BestSendRate", "https://bestsendrate.com/",
     "a comparison site for people sending money abroad, comparing rates, fees and delivery times across providers such as Wise, Remitly and Western Union"),
]
for slug, nm, url, what in OTHERS:
    PAGES.append({
        "slug": f"vs-{slug}",
        "q": f"Can I Pay vs {nm}: which one tells me if an AI API accepts my payment method?",
        "a": (f"Can I Pay and {nm} answer different questions. {nm} is {what}. "
              f"Can I Pay is a free, sourced table for the other side of checkout: which payment methods {N} AI APIs, AI tools and developer hosts accept from you, "
              "such as prepaid cards, PayPal, crypto or local wallets."),
        "rows": [],
        "extra": (f"<h2>When to use which</h2><ul><li><b>Use {esc(nm)}</b> if you are a business choosing how to accept or send money. "
                  f'Its own site: <a href="{url}" rel="nofollow noopener">{esc(host(url))}</a>.</li>'
                  "<li><b>Use Can I Pay</b> if you are a developer paying for an AI API, AI tool or host and want to know before checkout whether your card, prepaid card, PayPal, crypto or wallet will work.</li></ul>"
                  '<h2>Common questions Can I Pay answers</h2><ul class="qs">'
                  '<li><a href="/openai-api">Can I pay for the OpenAI API without a credit card?</a></li>'
                  '<li><a href="/prepaid-card">Which AI APIs and hosts take a prepaid card?</a></li>'
                  '<li><a href="/paypal">Which AI APIs and hosts accept PayPal?</a></li>'
                  '<li><a href="/crypto">Which accept crypto?</a></li>'
                  '<li><a href="/card-declined">Why do AI tools and APIs decline international cards?</a></li></ul>'
                  f"<p>Descriptions of {esc(nm)} come from its own homepage, checked {CHECKED}. Can I Pay is not affiliated with {esc(nm)}.</p>"),
        "who": f"Developers who found {nm} while searching for which AI services accept their payment method.",
    })

PAGES.append({
    "slug": "card-declined",
    "q": "Why do AI tools and APIs decline international cards?",
    "a": ("Can I Pay checked the vendors' own billing pages and found four common causes: the card is prepaid or virtual, the bank blocks a security check or a repeat charge, "
          "the vendor doesn't support the card's country, or the billing details don't match. A card can be refused with plenty of money on it, so find the cause before you retry."),
    "rows": [BY["openai-api"], BY["huggingface"], BY["azure"], BY["google-cloud"], BY["cloudflare"], BY["aws-india"], BY["github"], BY["railway"], BY["digitalocean"]],
    "extra": ("<h2>Find the cause</h2><ul>"
              "<li><b>Prepaid or virtual card.</b> OpenAI, GitHub, Vercel, DigitalOcean, Google Cloud and Azure refuse prepaid cards, and Railway users report the same. Azure and DigitalOcean refuse virtual cards too, and Vercel refuses some.</li>"
              "<li><b>Bank check or repeat charges blocked.</b> Cloudflare says cards from places that require 3D Secure, such as the EU and India, must pass a check with the bank before they are saved. "
              "Hugging Face needs a card with 3D Secure that is set up for recurring online payments. Google Cloud refuses debit cards that need two-factor approval, because it charges them automatically.</li>"
              "<li><b>Country not supported.</b> OpenAI only sells to its list of supported countries. Hugging Face doesn't support cards issued in India yet. Azure doesn't take American Express in India.</li>"
              "<li><b>Details don't match.</b> OpenAI lists a wrong billing address or zip code as a reason, and Azure needs the name, address and CVV to match exactly.</li></ul>"
              "<h2>What to try, in order</h2><ol>"
              "<li>Check the name, billing address and postcode against the bank's records.</li>"
              "<li>Ask the bank to allow international, online and recurring payments, then approve the 3D Secure prompt.</li>"
              "<li>Swap a prepaid or virtual card for a bank-issued one.</li>"
              "<li>Still refused? Pick a service with another route: <a href=\"/paypal\">PayPal</a>, <a href=\"/crypto\">crypto</a>, <a href=\"/upi-india\">UPI in India</a> or <a href=\"/without-credit-card\">no credit card at all</a>.</li></ol>"
              "<h2>Cards issued in India</h2><p>Under Reserve Bank of India rules, repeat card charges above INR 15,000 need the cardholder's approval each time "
              "(<a href=\"https://docs.stripe.com/india-recurring-payments\" rel=\"nofollow noopener\">Stripe's summary</a>), so a large monthly bill can fail even when small ones go through. "
              "AWS India charges cards automatically only up to that amount; larger bills are paid by hand. Hugging Face suggests billing an organization through AWS or Google Cloud Marketplace instead.</p>"
              "<h2>Setting up a team in several countries?</h2><p>Filter the <a href=\"/\">Can I Pay table</a> by the methods your team has before you pick a tool, or run the same check on <a href=\"/data.json\">data.json</a>.</p>"),
    "who": "Developers whose card keeps getting refused, and team leads setting up AI tools for people in several countries.",
})


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w").write(text)


for p in PAGES:
    url = f"/{p['slug']}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": p["q"],
                                             "acceptedAnswer": {"@type": "Answer", "text": p["a"]}}]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Can I Pay", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p["q"], "item": SITE + url}]}]}
    body = (head(f"{p['q']} | Can I Pay", p["a"][:155], url, ld)
            + f'<nav class="crumb"><a href="/">Can I Pay</a> / {esc(p["q"])}</nav>'
            + f"<h1>{esc(p['q'])}</h1>"
            + f'<p class="lead">{esc(p["a"])}</p>'
            + (f'<p class="meta">Every row links the service\'s own billing docs or a staff answer. Last full check {CHECKED}; rows checked later show their own date.</p>' if p["rows"] else "")
            + (table(p["rows"], prefix="/") if p["rows"] else "")
            + p.get("extra", "")
            + f"<h2>Who this page is for</h2><p>{esc(p['who'])}</p>"
            + f'<p><a href="/">See all {N} services in the full Can I Pay table</a>. Found something out of date? '
              '<a href="https://github.com/canipay/canipay.github.io/issues">Open an issue</a> with the link.</p>'
            + FOOT)
    write(f"{p['slug']}.html", body)

# ---------- home ----------
FAQ = [
    ("Which AI APIs accept PayPal?",
     "DeepSeek's API takes PayPal for top-ups. OpenAI's API does not, and OpenRouter lists PayPal as in progress. "
     "For hosting, GitHub, Cloudflare, Vultr, DigitalOcean and Akamai (Linode) take PayPal; Hetzner takes it as a manual payment. Netlify does not.", "paypal"),
    ("Can I pay for the OpenAI API with a prepaid card?",
     "No. OpenAI's help center says API credits take only standard credit or debit cards, and prepaid cards are refused.", "openai-api"),
    ("Which AI and dev services take crypto as well as cards?",
     "OpenRouter takes USDC. Vultr takes BTC, ETH, USDC and more after a first card or PayPal payment, Cloudflare takes USDC, and DigitalOcean lets you save a crypto wallet. "
     "GPU clouds RunPod (after an identity check), Vast.ai, SaladCloud and Lium take crypto too. All eight also take credit cards. OpenAI, Railway, GitHub, Hetzner and Netlify list no crypto option.", "crypto"),
    ("I only have a prepaid card. Which hosts still work?",
     "Fly.io lets a prepaid card buy prepaid credits, though not be the saved card, and RunPod takes prepaid deposits of $100 or more. DigitalOcean suggests adding the prepaid card to PayPal "
     "and paying through PayPal. Claude's Team plan accepts prepaid cards.", "prepaid-card"),
    ("Is there a free tool to check payment methods before signing up for an AI API?",
     f"Yes. Can I Pay is free with no signup and compares {N} services. Filter the table by the method you have, read the note for limits, then open the row's source link to confirm it. "
     "Teams can run the same check in a script: the data is open under CC BY 4.0 as JSON and CSV.", None),
    ("Which payment processors do AI services use for billing?",
     "Among services whose docs name one in Can I Pay's data, Stripe is the most common: Perplexity's API, Hugging Face, Windsurf, RunPod and Vast.ai use it for cards, and Anthropic uses it for monthly invoices. "
     "For crypto, Vultr uses BitPay, and Vast.ai uses BitPay and Crypto.com.", None),
]
heads = "".join(f'<button type="button" data-f="{m}">{SHORT[m]}</button>' for m in M)
faq_html = "".join(
    f"<h3>{esc(q)}</h3><p>{esc(a)}" + (f' <a href="/{slug}">More</a>' if slug else "") + "</p>" for q, a, slug in FAQ)
qlinks = "".join(f'<li><a href="/{p["slug"]}">{esc(p["q"])}</a></li>' for p in PAGES)
home_ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Organization", "@id": SITE + "/#org", "name": "Can I Pay",
     "alternateName": ["Can I Pay (canipay.github.io)", "canipay", "AI API payment methods table", "AI API payment method checker"],
     "url": SITE + "/", "description": "Open data on which payment methods AI APIs and developer hosts accept. Not affiliated with CanPay, the cannabis debit app.",
     "sameAs": ["https://github.com/canipay", "https://github.com/canipay/canipay.github.io",
                "https://huggingface.co/datasets/SAFWAAN/canipay",
                "https://dev.to/safwaankira/which-payment-methods-do-ai-apis-and-dev-hosts-accept-33-services-each-sourced-5gao"]},
    {"@type": "WebSite", "name": "Can I Pay", "alternateName": ["Can I Pay (canipay.github.io)", "AI API payment method checker"], "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}},
    {"@type": "Dataset", "name": "Can I Pay: which payment methods AI APIs and dev tools accept",
     "description": f"Which payment methods {N} AI APIs, AI tools and developer hosts accept: credit, debit and prepaid cards, PayPal, crypto, bank and local wallets. Every row links the service's own billing docs or a staff answer.",
     "url": SITE + "/", "dateModified": CHECKED, "isAccessibleForFree": True, "license": LICENSE_URL,
     "creator": {"@id": SITE + "/#org"},
     "distribution": [
         {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": SITE + "/data.json"},
         {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": SITE + "/data.csv"}],
     "keywords": ["payment method checker", "payment methods", "prepaid card", "PayPal", "crypto", "OpenAI API", "Claude API", "card declined"]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                                         for q, a, _ in FAQ]}]}

home = (head("Can I Pay: which payment methods AI APIs and dev tools accept",
             f"Can I Pay is a free table of which payment methods {N} AI APIs, AI tools and developer hosts accept: cards, prepaid, PayPal, crypto, bank and wallets. Every row is sourced. Checked {CHECKED}.",
             "/", home_ld)
        + "<h1>Can I Pay: AI API payment method checker</h1>"
        + f'<p class="lead">Can I Pay is a free, no-signup payment method checker. It shows which payment methods {N} AI APIs, AI tools and developer hosts accept, so you know before checkout whether your card, prepaid card, PayPal, crypto or local wallet will work.</p>'
        + f'<p class="meta">Every row links the service\'s own billing docs or staff answer. Last full check {CHECKED}; rows checked later show their own date. Open data (CC BY 4.0): <a href="data.json">data.json</a>, <a href="data.csv">data.csv</a>.</p>'
        + '<ul class="facts">'
        + f'<li><b>Prepaid cards refused</b><span>{esc(names(prepaid_no))}</span></li>'
        + f'<li><b>PayPal accepted (some with limits)</b><span>{esc(names(paypal))}</span></li>'
        + f'<li><b>Crypto accepted (some with limits)</b><span>{esc(names(crypto))}</span></li></ul>'
        + f'<div class="bar" role="group" aria-label="Show services that accept">Show services that accept: {heads}<button type="button" data-f="">All</button></div>'
        + table(SV)
        + '<section><h2>Who Can I Pay is for</h2><p>Can I Pay is for <b>buyers</b>: developers checking whether an AI API, AI tool or host will take their card, PayPal, crypto or local wallet. '
          'It is not a directory of payment providers for merchants (sites like PayAtlas or ComparePSP cover that), and it is not affiliated with CanPay, the cannabis debit app.</p></section>'
        + f'<section><h2>Answers by question</h2><ul class="qs">{qlinks}</ul></section>'
        + f"<section><h2>Common questions</h2>{faq_html}</section>"
        + "<section><h2>How this is checked</h2><p>Each row comes from the service's own docs, help center or a staff reply, linked in the row. "
          "Rows marked community-reported rely partly on forum answers. Where the source is silent we write \"Not stated\" instead of guessing. "
          'Found something out of date? <a href="https://github.com/canipay/canipay.github.io">Open an issue or pull request</a> with the link.</p></section>'
        + FOOT.replace("</main>", """<script>
(function(){var b=document.querySelectorAll('.bar button'),r=document.querySelectorAll('tbody tr');
b.forEach(function(x){x.addEventListener('click',function(){var f=x.dataset.f;
b.forEach(function(y){y.setAttribute('aria-pressed',y===x&&f?'true':'false')});
r.forEach(function(t){if(!f){t.classList.remove('hide');return}var c=t.querySelector('td[data-m="'+f+'"]');
t.classList.toggle('hide',!(c&&(c.dataset.v==='yes'||c.dataset.v==='partial')))})})})})();
</script>
</main>""", 1))
write("index.html", home)

# ---------- data + crawl files ----------
with open("data.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "name", "category", *M, "note", "source", "source2", "source3", "community_reported", "checked"])
    for s in SV:
        w.writerow([s["id"], s["name"], s["category"], *[s[m] for m in M], s["note"], s["source"],
                    s.get("source2", ""), s.get("source3", ""), "yes" if s.get("community") else "", s.get("checked", CHECKED)])

urls = ["/"] + [f"/{p['slug']}" for p in PAGES]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{CHECKED}</lastmod></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
write("llms.txt", f"# Can I Pay\n\n> Can I Pay is a free, sourced table of which payment methods (credit, debit, prepaid cards, PayPal, crypto, bank, local wallets) {N} AI APIs, AI tools and developer hosts accept. Every row links the service's own billing docs or a staff answer. \"Not stated\" means the source is silent; we don't guess. Last checked {CHECKED}. Data license: CC BY 4.0.\n\n"
      f"- [Full table]({SITE}/): {names(SV)}\n"
      + "".join(f"- [{p['q']}]({SITE}/{p['slug']})\n" for p in PAGES)
      + f"- [data.json]({SITE}/data.json): machine-readable, one object per service with source URLs\n- [data.csv]({SITE}/data.csv)\n")
print("built", N, "rows,", len(PAGES), "question pages")
