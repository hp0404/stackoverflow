# Stack Overflow: weekly top questions

The highest-voted questions of the past week in three tags, refreshed every Monday
by a GitHub Action. Last update: <!-- date starts -->2026-12-07<!-- date ends -->

<table><tr><td valign="top" width="33%">

### sql
<!-- sql starts -->
* [How to use MIN() inside a COALESCE statement in SQL](https://stackoverflow.com/questions/80019484/how-to-use-min-inside-a-coalesce-statement-in-sql) - 5 votes
* [How can I match each trade to the latest quote at or before its timestamp for the same stock?](https://stackoverflow.com/questions/80019601/how-can-i-match-each-trade-to-the-latest-quote-at-or-before-its-timestamp-for-th) - 2 votes
* [How can I add the mean temperature per device to every row in DolphinDB without collapsing the rows?](https://stackoverflow.com/questions/80019437/how-can-i-add-the-mean-temperature-per-device-to-every-row-in-dolphindb-without) - 1 vote
<!-- sql ends -->
</td><td valign="top" width="34%">

### python
<!-- python starts -->
* [Controlled, atomic cancellation in SymPy](https://stackoverflow.com/questions/80019790/controlled-atomic-cancellation-in-sympy) - 14 votes
* [Tkinter sends mouse events to widget when expanding it with double-click on the titlebar on Windows](https://stackoverflow.com/questions/80019633/tkinter-sends-mouse-events-to-widget-when-expanding-it-with-double-click-on-the) - 8 votes
* [Trying to df.pivot() after pd.concat() to make a table but I got "ValueError: Index contains duplicate entries, cannot reshape"](https://stackoverflow.com/questions/80019986/trying-to-df-pivot-after-pd-concat-to-make-a-table-but-i-got-valueerror-in) - 6 votes
* [More performant algorithm to find the distance between land and water on a list of lists in python](https://stackoverflow.com/questions/80020399/more-performant-algorithm-to-find-the-distance-between-land-and-water-on-a-list) - 5 votes
* [How to fix unstable response and steady-state error in a python RK4 state space PD controller simulation](https://stackoverflow.com/questions/80020610/how-to-fix-unstable-response-and-steady-state-error-in-a-python-rk4-state-space) - 5 votes
<!-- python ends -->
</td><td valign="top" width="33%">

### r
<!-- r starts -->
* [When downloading GBIF data using geodata, the download stops at 10,200 records](https://stackoverflow.com/questions/80020055/when-downloading-gbif-data-using-geodata-the-download-stops-at-10-200-records) - 2 votes
* [ggplot custom legend for multiple data frames](https://stackoverflow.com/questions/80019490/ggplot-custom-legend-for-multiple-data-frames) - 1 vote
<!-- r ends -->
</td></tr></table>

## How it works

`build_readme.py` asks the [Stack Exchange API](https://api.stackexchange.com/docs/questions)
for the top 5 questions by votes in each tag, created in the 7 days before the run, and
rewrites the sections between the `<!-- tag starts -->` / `<!-- tag ends -->` markers above.
`.github/workflows/build.yml` runs it every Monday at 06:00 UTC (or by hand from the
Actions tab) and commits README.md if it changed.

To change the tags, edit `TAGS` in `build_readme.py` and add a matching marker pair here.

```bash
uv run build_readme.py                                  # refresh README.md locally
uv run ruff format && uv run ruff check && uv run ty check  # lint, as in CI
```

*Inspired by [simonw](https://github.com/simonw/simonw).*
