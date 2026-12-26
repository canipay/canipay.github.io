# Can I Pay

Which payment methods AI APIs, AI tools and developer hosts accept: credit, debit and prepaid cards, PayPal, crypto, bank and local wallets. Every row links the service's own billing docs or a staff answer.

Live: https://canipay.github.io/ · Dataset: https://huggingface.co/datasets/SAFWAAN/canipay

Can I Pay is for buyers checking before checkout. It is not a directory of payment providers for merchants, and it is not affiliated with CanPay, the cannabis debit app.

## The table (full check 2026-12-06, Lium 2026-12-27)

| Service | Credit | Debit | Prepaid | PayPal | Crypto | Bank | Wallets | Source |
|---|---|---|---|---|---|---|---|---|
| OpenAI API | Yes | Yes | No | No | No | Not stated | Not stated | [help.openai.com](https://help.openai.com/en/articles/7232916-why-was-my-credit-card-declined) |
| Anthropic Claude API (Console) | Yes | Not stated | Not stated | Not stated | Not stated | Limited | Not stated | [support.claude.com](https://support.claude.com/en/articles/8977456) |
| Claude Team plan | Yes | Yes | Yes | No | No | No | Not stated | [support.claude.com](https://support.claude.com/en/articles/12997503) |
| OpenRouter | Yes | Not stated | Not stated | No | Limited | Not stated | Limited | [openrouter.ai](https://openrouter.ai/docs/faq) |
| DeepSeek API | Yes | Yes | Not stated | Yes | No | Not stated | Yes | [api-docs.deepseek.com](https://api-docs.deepseek.com/faq) |
| Google Cloud (incl. Gemini API billing) | Yes | Limited | No | Not stated | Not stated | Limited | Limited | [docs.cloud.google.com](https://docs.cloud.google.com/billing/docs/resources/upi-payment-india) |
| AWS (India accounts) | Yes | Yes | Not stated | Not stated | Not stated | Limited | Limited | [docs.aws.amazon.com](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/edit-aispl-payment-method.html) |
| GitHub (Copilot, Pro, Actions) | Yes | Not stated | No | Yes | No | Limited | Not stated | [docs.github.com](https://docs.github.com/en/billing/reference/supported-payment-methods) |
| Cursor | Yes | Not stated | Not stated | Not stated | Not stated | Not stated | Yes | [docs.grok.com](https://docs.grok.com/x-subscription/payment-methods.md) |
| Vercel | Yes | Yes | No | No | No | Limited | No | [vercel.com](https://vercel.com/docs/plans/pro-plan/billing) |
| Railway | Yes | Not stated | No | No | No | Limited | No | [docs.railway.com](https://docs.railway.com/pricing/faqs) |
| Fly.io | Yes | Not stated | Limited | No | Not stated | Limited | Limited | [docs.fly.io](https://docs.fly.io/about/billing) |
| Cloudflare | Yes | Not stated | Limited | Yes | Yes | Limited | Yes | [developers.cloudflare.com](https://developers.cloudflare.com/billing/get-started/update-billing-info/) |
| DigitalOcean | Yes | Yes | No | Limited | Limited | Limited | Limited | [docs.digitalocean.com](https://docs.digitalocean.com/products/billing/pay-bills/) |
| Hetzner | Yes | Not stated | Not stated | Limited | No | Yes | No | [docs.hetzner.com](https://docs.hetzner.com/general/billing-and-account-management/billing-at-hetzner/payment-overview) |
| Vultr | Yes | Yes | Not stated | Yes | Limited | Limited | Yes | [docs.vultr.com](https://docs.vultr.com/support/platform/billing/what-payment-methods-do-you-accept) |
| xAI API (Grok) | Yes | Not stated | Not stated | Not stated | Not stated | Yes | Not stated | [docs.x.ai](https://docs.x.ai/console/billing) |
| Groq API | Yes | Not stated | Not stated | Not stated | Not stated | Yes | Not stated | [console.groq.com](https://console.groq.com/docs/billing-faqs) |
| Together AI | Yes | Yes | No | Not stated | Not stated | Limited | Not stated | [docs.together.ai](https://docs.together.ai/docs/billing-payment-methods) |
| Fireworks AI | Yes | Not stated | Not stated | Not stated | Not stated | Not stated | Not stated | [fireworks.ai](https://fireworks.ai/blog/fireworks-prepaid-billing) |
| Perplexity API | Yes | Not stated | Not stated | Not stated | Not stated | Limited | Not stated | [docs.perplexity.ai](https://docs.perplexity.ai/getting-started/api-groups) |
| ElevenLabs | Yes | Not stated | Limited | Not stated | Not stated | Not stated | Yes | [elevenlabs.io](https://elevenlabs.io/docs/help-center/account/payment-billing/what-kind-of-payment-is-accepted) |
| Hugging Face | Limited | Not stated | Not stated | Not stated | Not stated | Limited | Not stated | [huggingface.co](https://huggingface.co/docs/hub/billing) |
| Windsurf | Yes | Yes | Not stated | Not stated | Not stated | Not stated | Yes | [docs.devin.ai](https://docs.devin.ai/desktop/accounts/usage) |
| Microsoft Azure | Yes | Limited | No | Not stated | Not stated | Limited | Limited | [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/cost-management-billing/troubleshoot-billing/troubleshoot-declined-card) |
| Akamai Cloud (Linode) | Yes | Yes | Not stated | Yes | Not stated | Limited | Limited | [techdocs.akamai.com](https://techdocs.akamai.com/cloud-computing/docs/manage-payment-methods) |
| Scaleway | Yes | Yes | No | Not stated | Not stated | Yes | Not stated | [www.scaleway.com](https://www.scaleway.com/en/docs/billing/how-to/add-payment-method/) |
| RunPod | Yes | Not stated | Limited | Not stated | Yes | Limited | Not stated | [docs.runpod.io](https://docs.runpod.io/accounts-billing/billing) |
| Vast.ai | Yes | Not stated | Not stated | No | Yes | Not stated | Not stated | [docs.vast.ai](https://docs.vast.ai/guides/reference/billing) |
| SaladCloud | Yes | Yes | Not stated | Not stated | Yes | Not stated | Not stated | [docs.salad.com](https://docs.salad.com/general/explanation/billing) |
| Lium | Yes | Not stated | Not stated | Not stated | Yes | Not stated | Not stated | [docs.lium.io](https://docs.lium.io/pod-users/billing) |
| Lambda Cloud | Yes | No | No | No | No | No | No | [docs.lambda.ai](https://docs.lambda.ai/public-cloud/on-demand/billing) |
| Netlify | Yes | Not stated | Not stated | No | No | Limited | Yes | [docs.netlify.com](https://docs.netlify.com/manage/accounts-and-billing/billing/manage-payments/) |
| Docker | Yes | Not stated | Not stated | Not stated | Not stated | Limited | Yes | [docs.docker.com](https://docs.docker.com/subscription-billing/manage/payment-method/) |

Yes = accepted. No = not accepted. Limited = accepted with conditions (see the note on the site). Not stated = the source doesn't say; we don't guess. In `data.json` and `data.csv` these are `yes`, `no`, `partial` and `unknown`.

## Data

- `data.json`: the source of truth, one object per service, with `source` links and a `checked` date
- `data.csv`: the same data as CSV
- `build.py`: regenerates the site pages, `data.csv`, `sitemap.xml` and `llms.txt` from `data.json` (`python3 build.py`)

Values: `yes`, `no`, `partial` (shown as Limited: accepted with conditions, see the note), `unknown` (shown as Not stated: the source doesn't say; we don't guess).

## Fix a row

Open an issue or pull request that edits `data.json` and links the page that proves the change. Rows without a source link aren't merged.

Vendors can suggest their own service. Please say you work there. We check every cell against public docs and may wait if the docs are new or disagree with each other. A listing isn't an endorsement and can't be bought.

Maintained by @heist_celo. Not affiliated with any listed service. No paid placements. Data licensed CC BY 4.0 (see LICENSE).
