# Bayesian Regime Detection Engine for Indian Equity Markets

**A quantitative research project exploring market regime identification, Bayesian uncertainty estimation, and model ensembling.**

> Direction over price. Calibrated probability over point forecasts.

## Overview

Financial markets operate under changing conditions, commonly referred to as *market regimes*. These regimes influence market returns, volatility, correlations, investor behaviour, and portfolio risk.

This project aims to develop a Bayesian regime detection engine for Indian equity markets. It explores how statistical and machine learning models can identify prevailing market regimes, estimate regime probabilities, quantify predictive uncertainty, and improve the reliability of regime classification through model ensembling.

The primary objective is to investigate whether combining complementary regime detection models produces more reliable and better-calibrated predictions than individual models.

## Research Objectives

- Identify distinct market regimes in Indian equity markets.
- Implement and evaluate statistical and Bayesian regime detection models.
- Compare individual models based on classification performance and probabilistic accuracy.
- Investigate uncertainty estimation and probability calibration.
- Explore model ensembling and Bayesian model averaging.
- Evaluate the usefulness of regime probabilities for portfolio risk assessment and allocation decisions.

## Market Regime Classification

The project investigates five market regimes:

| Regime | Description |
|---|---|
| Risk-On | Optimistic market conditions and increasing risk appetite. |
| Risk-Off | Defensive market behaviour and declining risk appetite. |
| Transitional | A period of changing or conflicting market conditions. |
| Late-Cycle | Mature expansion with signs of weakening market conditions. |
| Post-Shock | Market stabilisation following a significant disruption. |

## Methodological Framework

The research explores the following modelling approaches:

**1. Statistical Regime Detection**
- Hidden Markov Models (HMM)
- Gaussian HMM
- Regime-switching models

**2. Bayesian Modelling**
- Bayesian Hidden Markov Models
- Bayesian inference and posterior estimation
- Bayesian Neural Networks

**3. Deep Learning and Time-Series Models**
- Monte Carlo Dropout
- Variational Bayesian Neural Networks
- Deep Ensembles
- Time-series foundation models

**4. Sequential Inference**
- Sequential Monte Carlo
- Particle Filtering
- Bayesian Online Changepoint Detection

**5. Model Ensembling and Calibration**
- Bayesian Model Averaging
- Stacking
- Conformal Prediction
- Probability Calibration

These approaches will be evaluated individually and in combination.

## Data

The research focuses on Indian financial markets, with candidate data inputs including:

- Nifty 50
- Nifty Midcap 100
- Nifty Smallcap 100
- India VIX
- USD/INR exchange rate
- Indian government bond yields
- FII and DII investment flows
- Mutual fund SIP flows

The feature set will incorporate market returns, volatility, market breadth, macroeconomic indicators, and institutional flows, subject to data availability and quality.

## Model Evaluation

Models will be evaluated across multiple dimensions:

| Evaluation Dimension | Purpose |
|---|---|
| Classification Performance | Assess regime identification quality. |
| Probabilistic Performance | Evaluate the quality of predicted regime probabilities. |
| Calibration | Determine whether predicted confidence reflects observed outcomes. |
| Model Comparison | Compare individual models against ensemble approaches. |
| Stability | Examine behaviour across different market periods. |
| Portfolio Relevance | Investigate whether regime information improves risk assessment and allocation decisions. |

Evaluation will use time-aware validation to reduce look-ahead bias and avoid inappropriate random train-test splits.

## Technology Stack

- **Language:** Python
- **Data Analysis:** NumPy, Pandas, SciPy
- **Statistical Modelling:** Statsmodels, hmmlearn
- **Bayesian Modelling:** PyMC, NumPyro, ArviZ
- **Machine Learning:** Scikit-learn
- **Deep Learning:** PyTorch, TensorFlow
- **Visualisation:** Matplotlib, Seaborn

## Research Workflow

1. Market data acquisition and exploratory analysis.
2. Feature engineering and data preparation.
3. Baseline statistical regime detection.
4. Bayesian regime modelling.
5. Deep learning and time-series model evaluation.
6. Sequential inference and changepoint detection.
7. Model ensembling and probability calibration.
8. Backtesting, validation, and portfolio risk analysis.

## Current Research Scope

The initial research phase focuses on:

- Understanding market regime characteristics and transition behaviour.
- Building a historical Indian equity market dataset.
- Exploring statistical regime detection as a baseline.
- Investigating the relationship between market returns, volatility, macroeconomic variables and institutional flows.
- Establishing a reproducible data preparation and evaluation pipeline.

Subsequent phases will investigate Bayesian inference, sequential regime estimation, deep learning approaches, and probabilistic model ensembling.

## Research Philosophy

Model complexity alone does not establish research value.

The central question is whether more sophisticated modelling approaches provide measurable improvements in regime identification, uncertainty quantification, and practical financial decision-making.

All model improvements are treated as empirical hypotheses to be tested rather than assumed outcomes.

---

**Disclaimer:** This repository is intended for quantitative research and educational purposes. It does not constitute investment advice or a recommendation to trade financial instruments.
