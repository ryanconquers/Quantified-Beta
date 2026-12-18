## Concept 1: What Is a Market Regime?

A **market regime** refers to the current or prevailing conditions of the financial market over a period of time.

It helps us understand the overall market situation, including returns, volatility, investor pressure and market participation.

**Why can't we identify a market regime using index returns alone?**

Index returns only tell us how the overall index is performing. They don't tell us:
- How much the market is fluctuating (volatility).
- How many stocks are participating in the market movement (market breadth).

For example, two markets can have identical positive returns but completely different volatility and market breadth. Therefore, their underlying conditions may be different.

**Three important factors we discussed:**

1. Index Returns — Overall market performance.
2. Market Volatility — Extent of fluctuations in the market.
3. Market Breadth — Participation of individual stocks in market movements.

These three factors provide complementary information, but even combining them does not guarantee that we can accurately identify the market regime. We need additional information.

**My Research Understanding:**

- The five regimes (Risk-On, Risk-Off, Transitional, Late-Cycle and Post-Shock) are predefined categories used by our project.
- The actual market may exhibit characteristics of multiple regimes simultaneously.
- Some market conditions may not fit into any of the five predefined categories.
- A model can assign a high probability to a regime without necessarily being correct.
- Accuracy and probability calibration are different. Accuracy measures how often predictions are correct, while calibration measures whether the model's confidence reflects its actual reliability.
- We should evaluate models across individual regimes, not just their overall accuracy.
- Incorrectly identifying Risk-Off as Risk-On could be particularly dangerous for an investment manager.
- Combining multiple models is not automatically better. We need empirical evidence that an ensemble improves results.

**Core takeaway:** We should not blindly force market conditions into predefined categories or trust a single model. Our objective is to identify market behaviour as accurately as possible while understanding uncertainty and the limitations of our models.

## Concept 2: Understanding the Five Market Regimes

### 1. Risk-On
- A market environment characterised by sustained equity rallies, broad participation and investor confidence.
- Typical indicators include positive FII flows, low India VIX, rising Nifty and healthy market breadth.
- A few stocks or individual investors performing poorly does not automatically make the overall market Risk-Off.

### 2. Risk-Off
- A market environment characterised by drawdowns, deteriorating economic expectations, deleveraging and flight to quality.
- Investors may sell equities and move towards safer assets such as government securities.
- Selling pressure can push equity prices down even before company earnings deteriorate.
- A combination of indicators provides stronger evidence than any single indicator.

### 3. Transitional
- Represents a regime boundary where indicators conflict and directional conviction is low.
- A market can show signs of both Risk-On and Risk-Off.
- It is not simply another word for a hybrid market.
- Temporary fluctuations do not automatically indicate a Transitional regime.
- A market can remain in the same regime despite short-term changes in indicators.

### 4. Late-Cycle
- Represents a mature market expansion showing signs of fatigue.
- The index can continue rising even when fewer stocks participate in the rally.
- Narrow market breadth, stretched valuations and concentrated sector leadership are important indicators.
- Unlike Transitional, Late-Cycle has a more identifiable underlying pattern: mature expansion with weakening participation.

### 5. Post-Shock
- Represents stabilisation following an acute market drawdown.
- Typical indicators include declining volatility, narrowing credit spreads, oversold breadth and base-building.
- Narrowing credit spreads can indicate easing perceived credit risk.
- Post-Shock does not necessarily mean the market has fully recovered or entered Risk-On.
- Improving indicators over a short period are insufficient to establish a sustained Risk-On regime.

### Important Research Understandings
- Regime classification should consider multiple indicators rather than relying on one signal.
- A temporary fluctuation is not necessarily a regime change.
- Persistence matters: sustained improvement provides stronger evidence of a genuine change in market behaviour.
- Post-Shock does not have to transition directly into Risk-On; the market can stabilise for longer or deteriorate again.
- Late-Cycle and Transitional are different: Late-Cycle describes a mature expansion with signs of fatigue, while Transitional describes uncertainty around the prevailing regime.
- Regime classification should reflect the combined evidence and its persistence, not simply eliminate other possible regimes.

## Indian Market Data Ingestion and Exploration

### Q1. Why load 15 years of OHLC data for Nifty 50, Nifty Midcap 100 and Nifty Smallcap 100 instead of using only one index or a shorter historical period?

**Answer:**

We need all three indices to understand the behaviour of different market-capitalisation segments. Using only Nifty 50 would leave out the behaviour of mid-cap and small-cap stocks.

Fifteen years of historical data gives us a sufficiently long observation period to investigate recurring patterns and different market conditions instead of drawing conclusions from a short period.

**Key concepts:**
- Different market-cap segments can behave differently.
- Longer historical coverage helps identify recurring patterns.
- Historical patterns need to be tested rather than assumed to repeat.

---

### Q2. Why load additional datasets such as India VIX, USD/INR, 10Y Gilt, AAA-Gilt spread, FII/DII flows and monthly SIP totals alongside the Nifty indices?

**Answer:**

Market regimes cannot be understood using only index prices. We need additional indicators such as volatility, currency movements, institutional flows and other market variables to understand different dimensions of market behaviour.

**Key concepts:**
- India VIX: Market volatility and expected uncertainty.
- USD/INR: Currency movements.
- 10Y Gilt: Interest-rate environment.
- AAA-Gilt spread: Credit-market conditions.
- FII/DII flows: Institutional participation.
- SIP totals: Domestic investment activity.

---

### Q3. Why calculate mean, standard deviation, skewness and kurtosis of returns for the three indices?

**Answer:**

These statistics help us understand the return behaviour of large-cap, mid-cap and small-cap indices.

- Mean measures average returns.
- Standard deviation measures variability or volatility.
- Skewness measures the asymmetry of the return distribution.
- Kurtosis measures tail heaviness and the propensity for extreme observations.

For example, two indices may have the same average return, but one may have a much higher standard deviation, indicating greater volatility.

**Key concept:** Average returns alone cannot describe the complete risk and return behaviour of an index.

---

### Q4. Why visualise price paths, return distributions, India VIX and FII/DII flows instead of relying only on numerical statistics?

**Answer:**

Visualisation helps identify underlying patterns, trends, fluctuations and unusual behaviour that numerical summaries alone might not reveal.

Two indices can have the same average daily return but very different return distributions and price movements.

**Key concepts:**
- Price paths show how indices evolve over time.
- Return distributions show the spread and shape of returns.
- India VIX charts show changes in market volatility.
- FII/DII charts show changes in institutional flows.

Statistics summarise numerical behaviour; visualisations help reveal its shape and evolution over time.

---

### Q5. Why check missing values, weekend observations and unusually large returns?

**Answer:**

We need to validate data quality before proceeding with analysis.

- Missing values help identify incomplete observations.
- Weekend observations need investigation because exchanges generally operate on trading days, although special weekend sessions can occur.
- Unusually large returns may represent genuine extreme market events or data errors and therefore need investigation.

**Key concepts:**
- Missing values should not automatically be deleted.
- Weekend observations should not automatically be treated as errors.
- Large returns should be investigated rather than automatically removed.
- Skewness measures asymmetry, while kurtosis measures tail heaviness.

---

### Q6. Why calculate rolling correlations between large-cap, mid-cap and small-cap indices, and across different asset classes?

**Answer:**

We calculate rolling correlations to understand whether different market-cap segments move together or behave differently.

Across asset classes, correlations help us understand historical relationships between equity markets, currencies, volatility and bond-market movements.

**Key concepts:**
- Correlations reveal the direction and strength of historical relationships.
- Rolling correlations show how these relationships change over time.
- Correlation does not establish causation.
- Correlation alone cannot predict future market movements.

---

### Overall takeaway

this strengthened my understanding of how historical market data is collected, validated, explored and statistically examined before it can be used in a quantitative market-regime detection framework.

## Frequentist Hidden Markov Model (Regime Persistence)

### Q1. If a regime has a stay probability of 0.80, what does "leaving" mean and how long does the regime last on average?

**Answer:**

The stay probability is the chance that tomorrow is in the same regime as today. "Leaving" means the regime ends and the market switches to a different regime. With a stay probability of 0.80, the chance of leaving on any given day is 1 - 0.80 = 0.20. The average length of the regime is 1 / 0.20 = 5 days.

**Key concepts:**
- Stay probability: the diagonal of the transition matrix; the chance the regime continues tomorrow.
- Leaving probability = 1 - stay probability.
- Expected regime duration = 1 / (1 - stay probability).
- Higher stay probability means a stickier, longer-lasting regime (0.96 -> 25 days, 0.90 -> 10 days, 0.80 -> 5 days).

---

### Q2. Why do we fit the regime model on returns instead of the Nifty price level?

**Answer:**

In 2013 Nifty went from 6,000 to 6,012 in a week and in 2026 from 26,000 to 26,052. Both are +0.2%. By seeing the returns, the model recognises both 2013 and 2026 as the same kind of market, because even if the starting points and years are different, the only thing the model sees is the percentage change. If it saw prices (6,012 vs 26,052), the two weeks would look different.

**Key concepts:**
- Returns look the same whatever the price level; prices do not.
- So a "calm" state learned on returns can come back in any year.

---

### Q3. Why does BIC rank a bigger model last even though it fits the data better?
**Answer:** BIC = misfit + penalty for every parameter, lower is better. Small model: 9600 + (20*4) = 9680. Big model: 9560 + (80*4) = 9880, so the small model wins. The big model loses because even though it improves the misfit by 40, it pays even more (240) because of its 60 extra parameters.

**Key concepts:**
- BIC trades fit against number of parameters
- A bigger model wins only if its fit improvement is larger than its extra penalty

---
### Q4. In a backtest, can you use the HMM's smoothed probability or only the filtered one?
**Answer:** Only the filtered one. On 13 March you don't know what happens on 20 March. The smoothed number is calculated using 20 March data, which doesn't exist yet on 13 March. Using the smoothed number in a backtest is cheating because it's calculated from data which hasn't arrived yet.

**Key concepts:**
- Filtered = uses data up to today only; smoothed = also uses future data
- Using future data in a backtest = look-ahead bias, so the profits aren't achievable

---
