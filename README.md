# ACoS & TACoS Calculator

A free, open-source, single-file calculator for marketplace advertising
efficiency. Open `index.html` in any browser — no build step, works offline.
The same logic is available as a Python module (`acos_tacos.py`).

## Questions and formulas

### What is ACoS?
ACoS (Advertising Cost of Sale) = ad spend ÷ ad-attributed sales × 100. It
answers: for every ₹100 of sales the ads are credited with, how many rupees
did the ads cost? An ACoS above 100% means ad spend exceeded ad-attributed
sales in that period.

### What is TACoS?
TACoS (Total Advertising Cost of Sale) = ad spend ÷ total sales × 100, where
total sales include organic (non-ad) sales. It answers: what share of the
whole business's revenue is being spent on ads?

### What is ROAS, and how is it related to ACoS?
ROAS (Return on Ad Spend) = ad-attributed sales ÷ ad spend. It is the inverse
of ACoS: ROAS = 100 ÷ ACoS %. An ACoS of 20% is a ROAS of 5×.

### Why is TACoS usually lower than ACoS?
Because the TACoS denominator (total sales) is larger than the ACoS denominator
(ad-attributed sales) whenever there are organic sales. Watching TACoS over
time shows whether the business is becoming more or less dependent on ads
overall, while ACoS shows the efficiency of the ads themselves. Neither number
is "good" or "bad" on its own — compare them with your product margin: if ACoS
is higher than your pre-advertising margin, the ad-attributed sales are losing
money before overheads.

## Worked example

Ad spend ₹10,000, ad-attributed sales ₹50,000, total sales ₹1,25,000:

- ACoS = 10,000 ÷ 50,000 × 100 = **20%**
- TACoS = 10,000 ÷ 1,25,000 × 100 = **8%**
- ROAS = 50,000 ÷ 10,000 = **5×**
- Organic sales = 1,25,000 − 50,000 = **₹75,000 (60% of total)**

## Usage

- **Browser:** open `index.html`, enter your numbers, press Calculate.
- **Python:** `from acos_tacos import calculate_acos_tacos`.
- **Tests:** `python3 -m unittest` (also runs under `python3 -m pytest`).

Use figures from the same period and attribution window for all three inputs.

## About

Built by [DigiSkala](https://digiskala.com), an ecommerce and marketplace
growth agency in Noida, India. DigiSkala manages Amazon PPC and marketplace
advertising for brands — see [digiskala.com](https://digiskala.com) for
services and more free seller tools.

## Licence

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 DigiSkala.
