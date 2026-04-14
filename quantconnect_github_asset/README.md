# QuantConnect Market Structure Research Starter

A portfolio-grade starter repository for building, testing, and iterating systematic trading ideas in QuantConnect LEAN.

This project is designed for researchers and aspiring quants who want to convert discretionary market structure concepts into a testable research pipeline.

## What this project is

This repo gives you a practical starting point for:

- structuring a QuantConnect research workflow
- converting chart concepts into objective rules
- building a backtest-ready strategy scaffold
- presenting your work clearly on GitHub

It includes:

- a QuantConnect-ready Python algorithm
- a research specification document
- a portfolio case study write-up
- a local helper module for signal logic
- lightweight tests for core signal functions

## Strategy concept

The initial strategy is a **market structure pullback model**.

It uses simple proxies for discretionary ideas:

- **Trend filter:** fast EMA above slow EMA
- **Market structure shift proxy:** breakout above recent rolling high
- **Pullback condition:** price retraces toward the fast EMA after breakout
- **Session filter:** optional U.S. cash session timing
- **Risk framework:** fixed stop-loss and take-profit percentages

This is not presented as a finished edge. It is a **research scaffold** intended to help you test, reject, refine, or extend hypotheses.

## Repo structure

```text
quantconnect_github_asset/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── main.py
│   └── signal_utils.py
├── docs/
│   ├── research_spec.md
│   └── portfolio_case_study.md
└── tests/
    └── test_signal_utils.py
```

## How to use this project

### Option 1: Run on QuantConnect Cloud

1. Create a QuantConnect account.
2. Open a new Python project.
3. Copy `src/main.py` into the main algorithm file.
4. If needed, merge helper functions from `src/signal_utils.py` into the same file.
5. Run a backtest.
6. Inspect:
   - equity curve
   - drawdown
   - trade count
   - average win/loss
   - sensitivity to parameter changes

### Option 2: Use as a GitHub portfolio project

Push this repo to GitHub with a clean name such as:

- `quantconnect-market-structure-research`
- `systematic-market-structure-backtester`
- `lean-alpha-research-starter`

Then pin it on your profile and use the portfolio case study in interviews.

## What to say in interviews

You can position this project as:

> A systematic research project where I translated discretionary market structure concepts into objective rules, built a backtesting pipeline in QuantConnect, and evaluated robustness through parameter inspection and modular signal design.

That sounds materially stronger than “I made a trading bot.”

## Recommended next upgrades

### Research quality upgrades

- replace fixed exits with ATR-based exits
- use futures instead of SPY if your target domain is index execution
- run walk-forward testing
- add Monte Carlo trade resampling
- test regime segmentation
- compare breakout continuation vs mean reversion after displacement

### Engineering upgrades

- add configuration files
- add result logging
- add experiment tracking
- package reusable indicators
- connect to LEAN locally

## Caution

Most trading ideas fail when made objective.

That is not a bug. That is the point of the research process.

A good quant repo should help you **kill weak ideas quickly**.

## Suggested GitHub description

> QuantConnect LEAN starter project for translating market structure concepts into objective, backtestable systematic strategies.

## Suggested resume bullet

- Built a QuantConnect LEAN research project to convert discretionary market structure ideas into systematic signals, with modular signal logic, documented hypothesis design, and backtest-ready strategy architecture.
