# The AI-Powered Financial Statements Modeling Manual, 2nd ed.

Companion repository for *The AI-Powered Financial Statements Modeling Manual*, second edition, by Lucas E. Wall (Smart Data Track, 2026). The edition is released on December 15, 2026.

## What is here

| Folder | Contents | Status |
| --- | --- | --- |
| `pdf/` | The free PDF of the book | Posted on December 15, 2026 |
| `charters/` | A starter charter for each chapter's "Delegate this to an AI agent" box, with a validator | Available |
| `prompts/` | Every prompt printed in the book, by chapter, with the book's IDs (P1.1 to P14.6), ready to copy | Available |
| `models/abc-manufacturing/` | The script that computes every figure of the ABC Manufacturing running example (Chapters 10 to 13) and its output, `results.json` | Available |
| `tools/dcf-normalizer/` | A one-page tool that reads a DCF workbook and writes a neutral JSON case; it runs in your browser | Available |
| `company-of-the-year/2026-anthropic/` | The Company of the Year exercise (Section 14.9) and readers' submissions | Open; the launch valuation is posted on December 15, 2026 |
| `ERRATA.md` | Corrections to the printed book | Kept current |

Every table in the book carries a "data as of" date, so you can see how old the printed figures are.

## Running the ABC model

```
cd models/abc-manufacturing
python3 abc_model.py
```

It needs only the Python standard library. It prints every figure and writes `results.json`. The base-case enterprise value is 3,907.

## Reporting an error

Open an issue with the page or table number, what the book says and what it should say. Confirmed corrections go into `ERRATA.md`.

## License

The author's text, tables, models and code in this repository are licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0); see `LICENSE.md`. Company financial statements reproduced from SEC filings, and other material owned by others, are not covered.
