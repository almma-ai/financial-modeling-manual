# ABC Manufacturing Company (hypothetical)

The running example of Chapters 10 to 13. `abc_model.py` computes every figure printed for it: the history and forecast table, the 2024E free-cash-flow bridge, the DCF and its sensitivity grid, the scenarios, the Monte Carlo simulation (seed 2026, 10,000 runs), the mid-year convention and the two-stage fade.

Drivers: revenue growth 10%, operating costs 70% of revenue, depreciation 5%, capital expenditure 6%, working-capital investment 2% of revenue, tax 25%, WACC 10%, terminal growth 2%. The last actual year is 2023 (2023A).

```
python3 abc_model.py
```

The output is written to `results.json`. The figures are illustrative.
