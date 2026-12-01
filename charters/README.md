# Starter charters

One starter charter for each chapter's "Delegate this to an AI agent" box in *The AI-Powered Financial Statements Modeling Manual*, 2nd ed. Chapter 1 (section 1.6.4) explains the charter; Chapter 13 (section 13.8.1) works through the quarterly refresh.

Each file follows the open [Delegation Charter Specification](https://github.com/almma-ai/delegation-charter), version 0.1.3. Each is a draft: replace every value marked `REPLACE` (owner, reviewer, thresholds) before you build the agent, and keep the never-do list and stop rules.

| Chapter | Task | File |
| --- | --- | --- |
| 2 | A disclosure review of your valuation memo | [`ch02-disclosure-review.charter.json`](ch02-disclosure-review.charter.json) |
| 3 | Pulling three years of statements | [`ch03-statement-pull.charter.json`](ch03-statement-pull.charter.json) |
| 4 | A common-size income statement | [`ch04-common-size-income.charter.json`](ch04-common-size-income.charter.json) |
| 5 | Sorting the balance sheet | [`ch05-balance-sheet-sort.charter.json`](ch05-balance-sheet-sort.charter.json) |
| 6 | Rebuilding free cash flow | [`ch06-fcf-reconciliation.charter.json`](ch06-fcf-reconciliation.charter.json) |
| 7 | A model hygiene audit | [`ch07-model-hygiene-audit.charter.json`](ch07-model-hygiene-audit.charter.json) |
| 8 | Checking assumptions against history | [`ch08-assumption-range-check.charter.json`](ch08-assumption-range-check.charter.json) |
| 9 | The three ties, on every change | [`ch09-integration-ties.charter.json`](ch09-integration-ties.charter.json) |
| 10 | Sourcing the WACC inputs | [`ch10-wacc-inputs.charter.json`](ch10-wacc-inputs.charter.json) |
| 11 | Testing the forecast for consistency | [`ch11-forecast-consistency.charter.json`](ch11-forecast-consistency.charter.json) |
| 12 | The sensitivity table | [`ch12-sensitivity-table.charter.json`](ch12-sensitivity-table.charter.json) |
| 13 | Running the valuation each quarter | [`ch13-quarterly-refresh.charter.json`](ch13-quarterly-refresh.charter.json) |
| 14 | Pulling multiples for your peers | [`ch14-comparables.charter.json`](ch14-comparables.charter.json) |

## Check a charter

```
pip install jsonschema
python validate.py ch03-statement-pull.charter.json
```

The script tests the charter against the specification's JSON Schema, copied in `schema/` (CC BY 4.0, "Delegation Charter Specification, Lucas E. Wall, Almma.AI"). It runs on your machine and sends nothing anywhere.

## Fingerprint an agent

The specification's repository has a script that computes an agent's fingerprint from its configuration: its instructions, model, tools, files and settings. See the section "Binding: the agent fingerprint" in the specification.

## Registries

A registry stores charters, gives each an ID and lets anyone verify it. The specification never requires a particular registry. Almma, the company the book's author founded, is building one at charters.almma.ai.
