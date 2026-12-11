# Is the World Getting Better?

Live: https://is-the-world-getting-better.vercel.app

A nonpartisan, single-page site of long-run trends for the US and the world: what is improving and what is getting worse, each stat with a trend chart and a link to its official source.

## How the page is built

`index.html` is generated. Do not edit its `const D=` data block by hand.

```
python3 pipeline/integrate.py   # rebuilds index.html from pipeline/
```

The pipeline starts from `pipeline/current-stats.json` (the original set) and applies, in order:

1. `importance-audit.json`: cut trivial or duplicate stats
2. `longrun.json`: longer chart histories and new long-run stats
3. `fixes.json`: better measures and data fixes
4. `expansion.json`, `expansion2.json`: new stats
5. `factcheck-A/B/C.json`: independent fact-check corrections and cuts

Rules for any new stat are in `pipeline/research/` notes and the project rules: important, from a serious source, broadly agreed direction across the political spectrum, at least 3 real chart points, https source link, verified by an independent fact-check before publishing.

`pipeline/research/Stats removed.md` lists everything removed and why.

Row format: `[category, bigNumber, unit, title, description, sourceName, year, "t:YEAR:VAL,...", sourceUrl, chartLabel]`.
