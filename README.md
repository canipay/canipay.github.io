# Can I Pay

Which payment methods AI APIs, AI tools and developer hosts accept: credit, debit and prepaid cards, PayPal, crypto, bank and local wallets. Every row links the service's own billing docs or a staff answer.

Live: https://canipay.github.io/

## Data

- `data.json`: the source of truth, one object per service, with `source` links and a `checked` date
- `data.csv`: the same data as CSV
- `build.py`: regenerates `index.html` and `data.csv` from `data.json` (`python3 build.py`)

Values: `yes`, `no`, `partial` (accepted with limits, see the note), `unknown` (the source doesn't say; we don't guess).

## Fix a row

Open an issue or pull request that edits `data.json` and links the page that proves the change. Rows without a source link aren't merged.

Maintained by @heist_celo. Not affiliated with any listed service. No paid placements. Data licensed CC BY 4.0 (see LICENSE).
