"""Turn the engine's CSV files into one small file the website can read.

Run it again whenever the notebooks write new results:

    python build_data.py

It reads ../Data/processed and writes data/engine.js. Every number on the
website comes from here. The scores are worked out again from the CSV files
with the same formulas as the notebooks, then compared with what the notebooks
printed. If one does not match, the script stops.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).parent
DATA = HERE.parent / "Data" / "processed"
REGIMES = ["Risk-On", "Late-Cycle", "Transitional", "Post-Shock", "Risk-Off"]
MEMBERS = ["hmm", "bnn", "chronos", "timesfm"]
SETS = ["naive", "split", "APS", "mondrian", "ACI"]
HORIZON = 5                        # the engine predicts 5 trading days ahead
CASH = 0.05 / 252                  # cash earns 5% a year
WEIGHTS = np.array([1.0, 0.8, 0.7, 0.8, 0.4])   # equity held in each regime


def read(name, **kwargs):
    return pd.read_csv(DATA / name, index_col=0, parse_dates=True, **kwargs)


def rounded(values, digits):
    """Plain list with missing values as None, ready for JSON."""
    return [None if pd.isna(v) else round(float(v), digits) for v in values]


def per_mille(frame):
    """Probabilities as whole numbers out of 1000, one list per column."""
    return [(frame[c] * 1000).round().astype(int).tolist() for c in frame]


def check(name, got, expected, tolerance):
    if abs(got - expected) > tolerance:
        raise SystemExit(f"{name}: worked out {got:.4f}, notebook says {expected}")


# ---------------------------------------------------------------- load
feat = read("regime_features_v2.csv")
hmm = read("hmm5_filtered_probs_trainonly.csv")[REGIMES]
bayes = read("bayes_hmm_smoothed_probs.csv")
bocpd = read("day10_bocpd.csv")
particle = read("day10_pf_probs.csv")
rsvar = read("rsvar_smoothed_probs.csv")
members = read("day9_member_probs.csv", header=[0, 1])
ens = read("day9_ensemble_probs.csv")[REGIMES]
output = read("regime_output_v1.csv")
sets = read("day11_prediction_sets.csv")
back = read("day13_backtest_daily.csv")
var = read("day13_var_test.csv")
react = pd.read_csv(DATA / "day12_reactions.csv", index_col=0, keep_default_na=False)
overlay = pd.read_csv(DATA / "day12_overlay.csv")
facts = pd.read_csv(DATA / "day12_facts.csv", index_col=0)

days = hmm.index                                  # every day the HMM has read
feat = feat.reindex(days)
start = days.get_loc(ens.index[0])                # first day of the full engine
assert (days[start:start + len(ens)] == ens.index).all()

# The regime five days later, as the HMM labelled it. This is the target.
label = pd.Series(hmm.values.argmax(1), index=days)
truth = label.shift(-HORIZON).loc[ens.index].astype(int).values

# ---------------------------------------------------------------- scores
test = ens.index.year >= 2022                     # years no weight was fitted on
rows = np.arange(len(ens))
probs = {m: members[m][REGIMES].values for m in MEMBERS}
probs["ensemble"] = ens.values


def log_loss(p, mask):
    return float(-np.log(p[rows, truth][mask]).mean())


def hit_rate(p, mask):
    return float((p.argmax(1) == truth)[mask].mean())


def reliability(p, mask, bins=10):
    """Average confidence against how often it was right, bin by bin."""
    conf, hit = p.max(1)[mask], (p.argmax(1) == truth)[mask]
    which = np.clip(np.digitize(conf, np.linspace(0, 1, bins + 1)) - 1, 0, bins - 1)
    points = [(conf[which == b].mean(), hit[which == b].mean(), int((which == b).sum()))
              for b in range(bins) if (which == b).any()]
    ece = sum(abs(c - h) * n for c, h, n in points) / mask.sum()
    return float(ece), [[round(c, 4), round(h, 4), n] for c, h, n in points]


scores = {}
for name, p in probs.items():
    ece, points = reliability(p, test)
    scores[name] = {"loss": round(log_loss(p, test), 3), "hit": round(hit_rate(p, test), 3),
                    "ece": round(ece, 3), "points": points}

for name, loss, hit, ece in [("hmm", 1.226, .528, .083), ("bnn", 1.627, .503, .154),
                             ("chronos", 1.859, .394, .232), ("timesfm", 1.258, .556, .118),
                             ("ensemble", 1.070, .573, .029)]:
    check(f"{name} log loss", scores[name]["loss"], loss, .0011)
    check(f"{name} hit rate", scores[name]["hit"], hit, .0011)
    check(f"{name} calibration", scores[name]["ece"], ece, .0011)

same = label.loc[ens.index].values
unchanged = float((same == truth)[test].mean())   # guess: nothing changes in 5 days
always = pd.Series(truth[test]).value_counts(normalize=True).max()

# How often each true regime is spotted, and what it is mistaken for
confusion = pd.crosstab(truth[test], ens.values.argmax(1)[test]).reindex(
    index=range(5), columns=range(5), fill_value=0)

# ---------------------------------------------------------------- regimes
log_return = np.log(feat["Nifty50"]).diff() * 100
steps = pd.crosstab(label.values[:-1], label.values[1:]).reindex(
    index=range(5), columns=range(5), fill_value=0)
moves = steps.div(steps.sum(axis=1), axis=0)
spells = (label != label.shift()).cumsum()
lengths = label.groupby(spells).agg(["first", "size"])
profile = [{
    "days": int((label == k).sum()),
    "share": round(float((label == k).mean()), 4),
    "mean": round(float(log_return[label == k].mean()), 3),
    "vol": round(float(log_return[label == k].std()), 3),
    "spell": float(lengths.loc[lengths["first"] == k, "size"].median()),
    "longest": int(lengths.loc[lengths["first"] == k, "size"].max()),
} for k in range(5)]

# ---------------------------------------------------------------- prediction sets
truth_sets = truth[test]
listed = {s: sets[f"{s}_set"].fillna("").str.split("|") for s in SETS}
inside = pd.DataFrame({s: [REGIMES[t] in names for names, t in zip(listed[s], truth_sets)]
                       for s in SETS}, index=sets.index).astype(float)
rolling = inside.rolling(252).mean()
coverage = {s: {
    "all": round(float(inside[s].mean()), 3),
    "size": round(float(listed[s].map(len).mean()), 2),
    "worst": round(float(rolling[s].min()), 3),
    "years": [round(float(v), 3) for v in inside[s].groupby(inside.index.year).mean()],
    "regimes": [round(float(v), 3) for v in inside[s].groupby(truth_sets).mean()],
} for s in SETS}
for name, cover, size in [("naive", .964, 3.245), ("split", .907, 2.688), ("APS", .886, 2.756),
                          ("mondrian", .876, 2.503), ("ACI", .902, 2.576)]:
    check(f"{name} coverage", coverage[name]["all"], cover, .0011)
    check(f"{name} set size", coverage[name]["size"], size, .006)


def set_code(names):
    """A set of regimes as one number: bit 0 is Risk-On, bit 4 is Risk-Off."""
    return sum(1 << k for k, r in enumerate(REGIMES) if r in names)


# ---------------------------------------------------------------- backtest
NAMES = ["Hold 100%", "Engine HMM", "Static for HMM", "Engine ensemble", "Static for ensemble"]


def ir(a, b):
    gap = a - b
    return float(gap.mean() / gap.std() * 252 ** .5) if gap.std() > 1e-12 else None


def performance(frame):
    out = {}
    for name in NAMES:
        x = frame[name]
        growth = (1 + x).cumprod()
        static = frame["Static for " + name[7:]] if name.startswith("Engine") else None
        out[name] = {
            "cagr": round(100 * (growth.iloc[-1] ** (252 / len(x)) - 1), 2),
            "vol": round(100 * x.std() * 252 ** .5, 2),
            "sharpe": round((x - CASH).mean() / x.std() * 252 ** .5, 2),
            "fall": round(100 * (growth / growth.cummax().clip(lower=1) - 1).min(), 2),
            "ir": None if static is None else round(ir(x, static), 2),
        }
    return out


full, unseen = performance(back), performance(back.loc["2022":])
for table, name, key, expected in [
        (full, "Hold 100%", "cagr", 17.64), (full, "Engine ensemble", "cagr", 15.30),
        (full, "Engine ensemble", "fall", -24.33), (full, "Engine ensemble", "ir", .17),
        (unseen, "Engine ensemble", "ir", -.93), (unseen, "Engine ensemble", "cagr", 12.55),
        (unseen, "Static for ensemble", "cagr", 13.55), (unseen, "Engine HMM", "ir", -.27)]:
    check(f"{name} {key}", table[name][key], expected, .011)

# Could the edge be luck? Reshuffle history in one-month blocks, 2000 times.
gap = (back["Engine ensemble"] - back["Static for ensemble"]).values
rng, block = np.random.default_rng(42), 21
shuffled = []
for _ in range(2000):
    picks = (rng.integers(0, len(gap) - block, len(gap) // block + 1)[:, None]
             + np.arange(block)).ravel()[:len(gap)]
    shuffled.append(gap[picks].mean() / gap[picks].std() * 252 ** .5)
low, high = np.quantile(shuffled, [.05, .95])
covid = (back.index >= "2020-02-24") & (back.index <= "2020-12-31")
no_covid = ir(back["Engine ensemble"][~covid], back["Static for ensemble"][~covid])
check("IR range low", low, -1.19, .011)
check("IR range high", high, .78, .011)
check("IR without Covid", no_covid, -.81, .011)

by_year = back[NAMES].groupby(back.index.year).apply(lambda d: 100 * ((1 + d).prod() - 1))

# ---------------------------------------------------------------- stress cases
WINDOWS = {"Taper tantrum 2013": ("2013-05-17", "2013-05-22", "2013-09-30"),
           "IL&FS 2018": ("2018-08-28", "2018-09-14", "2018-10-31"),
           "Covid 2020": ("2020-01-14", "2020-02-24", "2020-12-31"),
           "Election 2024": ("2024-05-31", "2024-06-04", "2024-06-14")}
SIGNALS = [("Rupee stress flag", "Flag: rupee stress"), ("Small-cap gap flag", "Flag: small-cap gap"),
           ("VIX spike flag", "Flag: VIX spike"), ("Changepoint alarm", "Changepoint alarms in window"),
           ("HMM turns Risk-Off", "HMM first Risk-Off after shock"),
           ("Ensemble turns Risk-Off", "Ensemble first Risk-Off (5d ahead)")]


def day_number(text):
    """'2020-02-28 (day 4), ...' gives 4. No signal gives None."""
    return int(text.split("(day ")[1].split(")")[0]) if "(day " in text else None


cases = []
for name, (a, shock, b) in WINDOWS.items():
    first, hit_day, last = (int(days.searchsorted(pd.Timestamp(d))) for d in (a, shock, b))
    rows_here = overlay[overlay["case"] == name]
    cases.append({
        "name": name, "from": first, "shock": hit_day, "to": last,
        "signals": [[label_, day_number(react.loc[key, name]),
                     "n/a" if react.loc[key, name] == "n/a" else ""] for label_, key in SIGNALS],
        "before": react.loc["HMM regime on day before shock", name],
        "facts": {k: round(float(facts.loc[k, name]), 1) for k in facts.index},
        "overlay": [[r.iloc[1], *[round(float(v), 1) for v in r.iloc[2:]]]
                    for _, r in rows_here.iterrows()],
    })

# ---------------------------------------------------------------- changepoint alarms
p = bocpd["p_change_last10d"]
alarms, last_alarm = [], -99
for i in range(252, len(p)):
    if p.iloc[i] > .5 >= p.iloc[i - 1] and i - last_alarm > 21:
        alarms.append(int(days.get_loc(p.index[i])))
        last_alarm = i
check("alarms", len(alarms), 17, 0)

# ---------------------------------------------------------------- write
expo = pd.Series(hmm.values @ WEIGHTS, index=days)
engine = {
    "regimes": REGIMES, "version": str(output["model_version"].iloc[0]), "horizon": HORIZON,
    "start": start, "trainEnd": int(days.searchsorted(pd.Timestamp("2018-12-31"), side="right") - 1),
    "days": [d.strftime("%Y%m%d") for d in days],
    "nifty": rounded(feat["Nifty50"], 1), "midcap": rounded(feat["Midcap100"], 1),
    "smallcap": rounded(feat["Smallcap100"], 1), "vix": rounded(feat["IndiaVIX"], 2),
    "inr": rounded(feat["USDINR"], 2), "gilt": rounded(feat["Gilt10Y"], 2),
    "vol": rounded(feat["vol_21d"] * 100, 1),
    "hmm": per_mille(hmm), "equityHmm": rounded(expo * 100, 1),
    "change": rounded(bocpd["p_change_last10d"].reindex(days), 3),
    "bayesOff": per_mille(bayes[["riskoff_mean", "riskoff_lo", "riskoff_hi"]].reindex(days).fillna(0)),
    "alarms": alarms,
    "ensemble": per_mille(ens), "particle": per_mille(particle.reindex(ens.index)[REGIMES]),
    "members": {m: per_mille(members[m][REGIMES]) for m in MEMBERS},
    "setStart": int(days.get_loc(sets.index[0])),
    "sets": {s: [set_code(v) for v in listed[s]] for s in SETS},
    "rolling": {s: rounded(rolling[s], 3) for s in SETS},
    "crisis": {"day": [int(days.searchsorted(d, side="right") - 1) for d in rsvar.index],
               "mean": rounded(rsvar["crisis_mean"], 3), "lo": rounded(rsvar["crisis_lo"], 3),
               "hi": rounded(rsvar["crisis_hi"], 3)},
    "back": {n: rounded(back[n] * 100, 4) for n in NAMES},
    "equity": rounded(back["engine_equity"] * 100, 1),
    "scores": scores, "unchanged": round(unchanged, 3), "always": round(float(always), 3),
    "weights": {"hmm": .581, "bnn": .223, "chronos": .045, "timesfm": .151},   # from ensemble.ipynb
    "confusion": confusion.values.tolist(), "profile": profile, "moves": moves.round(3).values.tolist(),
    "coverage": coverage, "full": full, "unseen": unseen,
    "byYear": {n: rounded(by_year[n], 1) for n in NAMES},
    "luck": {"ir": full["Engine ensemble"]["ir"], "low": round(float(low), 2),
             "high": round(float(high), 2), "noCovid": round(no_covid, 2)},
    "var": [[int(days.get_loc(d)), round(r.VaR5 * 100, 2), round(r.actual * 100, 2), int(r.breach)]
            for d, r in var.iterrows()],
    "cases": cases,
}
out = HERE / "data" / "engine.js"
out.write_text("window.ENGINE = " + json.dumps(engine, separators=(",", ":"), ensure_ascii=False) + ";\n")
print(f"All checks passed. Wrote {out.name}, {out.stat().st_size / 1024:.0f} KB.")
