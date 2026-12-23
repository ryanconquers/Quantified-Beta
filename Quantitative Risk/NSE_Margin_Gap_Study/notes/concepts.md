# Daily revision: derivatives for the QRD poster

## Futures
A contract on NSE to buy or sell Nifty at a fixed price on a future date. Both sides are **obliged**.
- **Long** = gains when Nifty rises. **Short** = gains when Nifty falls.
- Loss % = market move %. So **margin % must be at least as big as the gap**.

## Options
A contract on NSE. The **buyer** pays a **premium** and gets a **right**. The **seller** keeps the premium and has an **obligation**.

| | Buyer (pays premium) | Seller (gets premium) |
|---|---|---|
| **Call contract** | right to **buy** at strike | must sell if asked |
| **Put contract** | right to **sell** at strike | must buy if asked |

- **Strike** = the fixed Nifty level in the contract. **Expiry** = the date it ends.
- Buyer's worst case = loses the premium. **Seller's worst case = no ceiling.**

## Margin
The deposit NSE holds from a trader so losses can be paid. If a loss is bigger than the margin, the **broker** pays the gap.
- NSE margin = **SPAN** (worst loss across 16 "what if" Nifty moves) + **exposure** (small extra buffer).

## Real example: 20 to 23 March 2020
- Nifty futures: Fri close **8,723** → Mon open **7,851** (about 10% gap) → Mon close **7,582**.
- Nifty **8,000 put**, expiry 26 Mar 2020: Fri premium **₹162.80** → Mon close **₹592.15**.
- Put seller, using Monday close: must buy at 8,000 when Nifty is 7,582 → ₹418 per unit, minus ₹162.80 premium = **₹255.20 net loss per unit**.
- One lot (75 units in 2020): **₹19,140 net loss**.

## Poster question
In his words: the poster checks whether the margin held was higher than the seller's loss; if not, the missing part is paid by the broker.

Does NSE margin cover short-option losses on Nifty gap days, and did the November 2024 changes fix it?
