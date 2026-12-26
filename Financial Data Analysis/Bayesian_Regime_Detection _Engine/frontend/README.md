# Regime Engine: the screen

A website that shows what the regime detection engine believed on each day, how sure it was, and whether it was right. It is plain HTML, CSS and JavaScript. There is nothing to install and no server.

**Open it:** double-click `index.html`.

| File | What it does |
|---|---|
| `build_data.py` | Reads the CSV files in `../Data/processed`, recomputes the scores, checks them against the notebooks, and writes `data/engine.js` |
| `data/engine.js` | The data the screen reads. Made by the script, so do not edit it by hand |
| `js/core.js` | Dates, number formats and small helpers |
| `js/panes.js` | The time charts and the shared date cursor |
| `js/landscape.js` | The five ridges you can turn |
| `js/intro.js` | The opening page |
| `js/monitor.js` | The Monitor screen |
| `js/views.js` | Models, Confidence, Stress, Backtest and Method |
| `js/app.js` | Tabs, keys and links |

After running the notebooks again, update the screen with `python build_data.py` (needs pandas and numpy). The script stops if a score no longer matches the number typed in it from the notebook, so update that number too if the change is on purpose.

This is a study of past data. It is not live and it is not advice.

After changing a file here, raise the number after `?v=` in `index.html`, so browsers fetch the new copy.

Typeface: Geist, under the SIL Open Font License (`fonts/OFL.txt`).
