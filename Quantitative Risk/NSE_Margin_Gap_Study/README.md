# NSE Margin Adequacy on Nifty Gap Days

Research project for the QRD 2027 poster (IIT Bombay).

## Question
Does NSE margin (SPAN + exposure) cover the losses of short Nifty options on gap days, and did the November 2024 rule changes fix it?

In plain words: on days when Nifty opens far from the previous close, was the margin NSE held from option sellers bigger than their loss? If not, the missing part is paid by the broker.

## Scope
- Nifty index options only
- Short out-of-the-money puts and calls, and short strangles
- Before vs after the November 2024 F&O rule changes

## Data
- NSE F&O daily bhavcopy (end of day prices for every contract)
  - Old format up to 5 July 2024: `content/historical/DERIVATIVES/YYYY/MON/foDDMONYYYYbhav.csv.zip`
  - UDiFF format from 8 July 2024
- Raw files are not committed; see `data/README.md`

## First worked example: 20 to 23 March 2020
- Nifty futures: Friday close 8,723 → Monday open 7,851 (about a 10% gap) → Monday close 7,582
- Nifty 8,000 put, expiry 26 Mar 2020: premium ₹162.80 on Friday
- Seller's net loss at Monday close: ₹255.20 per unit, ₹19,140 per lot (75 units)

## Plan
1. Find Nifty gap days from bhavcopy files
2. Measure short-option losses on each gap day
3. Rebuild the margin NSE would have charged (SPAN + exposure)
4. Compare loss vs margin, before and after Nov 2024

## Deadlines
- Abstract: 10 Jan 2027 (target 8 Jan)
- Final poster: 21 Jan 2027
- Conference: 5 to 6 Mar 2027
