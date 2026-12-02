"""Trade Deadline Decision Lab (tdl).

A small, transparent toolkit for evaluating MLB trade-deadline decisions with
information that was available at the time of each trade, and for comparing
those decisions with historical analogs.

Modules
-------
config      Paths, dates and documented modelling assumptions.
fetch       Cached downloads from public sources (MLB Stats API, Baseball-Reference
            WAR files, Baseball Savant, MLB.com articles).
war         Baseball-Reference WAR loading and split-by-stint helpers.
projection  Marcel-style WAR projection built only from pre-trade data.
playoff_sim Monte Carlo playoff odds and win leverage on any historical date.
valuation   Contract/control surplus, prospect tiers and scenario values.
evaluate    Ex ante evaluation of each side of a trade.
expost      Realized (ex post) value of each side of a trade.
analogs     Similarity matching between 2026 trades and historical trades.
backtest    Ex ante vs ex post comparison and sensitivity analysis.
figures     Plots used in the report.
"""

__version__ = "1.0.0"
