# Chapter 1: Mastering AI Tools — prompts

The prompts printed in Chapter 1 of *The AI-Powered Financial Statements Modeling Manual*, 2nd ed., with the same IDs as the book. Copy a prompt into your AI tool, replace anything in square brackets with your own company, data or period, and check every figure the answer gives you against the filing.

Chapter 1 prints its follow-ups as prompts of their own (P1.2 and P1.5), so they have their own boxes here.

## P1.1 Timeline Construction Prompt

```text
I want to learn how artificial intelligence has been used in finance. Please build a chronological overview from the 1980s to today with these requirements:
1. For each stage, describe the technology, the problem it was meant to solve, and its main limitation.
2. Name a financial institution or published source only if you are confident it is accurate. If you are not sure, say "example uncertain" instead of naming one.
3. For every specific claim (a date, a firm, a figure), tell me what kind of source I should check to confirm it.
4. Explain how each stage led to the next.
Do not invent statistics. If you do not know a figure, say so.
```

## P1.2 Follow-up: Check the Timeline

```text
Review the timeline you just gave me. List every specific factual claim in it (names, dates, figures). For each one, rate your confidence as high, medium or low and explain why. Then tell me which three claims I should verify first.
```

## P1.3 Process Across Eras Prompt

```text
Take the process of credit risk assessment and explain how it was done in three eras: rule-based expert systems, statistical machine learning, and large language models. For each era, explain what data was used, who made the final decision, what could go wrong, and how errors were detected. Finish by explaining what a credit analyst still has to do personally when an LLM is involved.
```

## P1.4 Capability Test Prompt

```text
I am attaching the most recent annual report (Form 10-K) of a company I know well. Using only this document:
1. Report total revenue, operating income and net cash from operating activities for the two most recent fiscal years.
2. For each figure, give the page and the statement or note where it appears.
3. Calculate the operating margin for both years and show the formula.
If a figure is not in the document, write "not found". Do not estimate.
```

## P1.5 Follow-up: Compare with Memory

```text
Now answer the same three questions without using the attached document, from your general knowledge only. Then compare the two sets of answers and explain any differences.
```

## P1.6 Weak Prompt

```text
How is Apple's liquidity?
```

## P1.7 Strong Prompt

```text
Using only the attached Form 10-K for Apple Inc.:
1. Calculate the current ratio (current assets / current liabilities) and the quick ratio ((cash and cash equivalents + current marketable securities + accounts receivable) / current liabilities) at the end of each of the two most recent fiscal years.
2. Present the results in a table with columns: metric, formula, fiscal year, inputs (in millions of USD), result (two decimal places), and source (statement and page).
3. In no more than 150 words, explain what changed between the two years and why, citing the relevant notes.
4. If any input is not reported separately, write "not found" and do not estimate it. List any assumptions you made.
```

## P1.8 Financial Ratio Analysis Prompt

```text
Analyze liquidity and profitability for [Company] using only the attached Forms 10-K and 10-Q.
Parameters:
- Period: the three most recent fiscal quarters
- Ratios: current ratio, quick ratio, operating margin and net profit margin; state the formula you use for each
- Format: a table with quarter-over-quarter comparison
- Precision: two decimal places; inputs in millions of USD
Required output:
1. Ratio calculations, with formulas and inputs
2. Quarter-over-quarter trend analysis
3. Notable changes requiring attention, each with the note or section of the filing that explains it
4. The page and statement for every input
If an input is not reported, write "not found". Do not estimate.
```

## P1.9 Cash Flow Analysis Prompt

```text
Perform a cash flow analysis of [Company] using only the attached Forms 10-K for the two most recent fiscal years.
Required components:
1. Operating cash flow ratio (cash from operations / current liabilities)
2. Free cash flow (cash from operations minus capital expenditures), with the line items used
3. Cash conversion cycle (days sales outstanding + days inventory outstanding - days payables outstanding), with the formula for each part
Output requirements:
- Show each calculation and cite the source line for each input
- Highlight year-over-year changes greater than 15%
- Identify potential red flags and explain why each matters
Finish with a list of the figures I should verify first.
```

## P1.10 Valuation Model Prompt

```text
I am building a five-year DCF model of [Company] in Excel. Do not produce a valuation. Instead, help me structure the model:
1. List the historical data I need from the attached Forms 10-K (past three years), and where in the filings to find each item.
2. Propose the revenue and margin drivers I should forecast, and explain how to choose an assumption for each.
3. Explain how to estimate the cost of equity with the CAPM and how to build the WACC, listing the inputs I must source myself (risk-free rate, beta, equity risk premium, cost of debt, tax rate) and where professionals usually find them.
4. Explain the two common terminal value methods and the main risk of each.
5. Suggest the sensitivity tables I should include.
For every step, tell me what to check in my own spreadsheet.
```

## P1.11 Interactive Building Prompt

```text
Let's build a financial analysis prompt together. Guide me through creating a prompt for analyzing a company's quarterly performance:
1. First, show me the essential components: purpose, scope, source documents, period, definitions, output format, precision and verification.
2. Then help me build it step by step, explaining what each addition prevents from going wrong.
3. Finally, show me how I would test whether the prompt works, using a company whose figures I can check.
```

## P1.12 Component Analysis Prompt

```text
Here is a prompt I wrote: [paste your prompt]. Evaluate it against these components: purpose, scope, source, period, definitions, format, precision and verification. For each missing or weak component, explain what could go wrong in the answer and suggest one sentence I could add. Do not rewrite the whole prompt for me.
```

## P1.13 Tutor Mode Prompt

```text
I am learning [topic, for example: the indirect method for the statement of cash flows]. Act as my tutor. Do not give me the answer. Ask me one question at a time, wait for my response, and give me a hint only if I am stuck. When I make an error, ask me a question that helps me find it myself. At the end, summarize what I understood well and what I should review.
```

## P1.14 Explain-Back Prompt

```text
Here is my explanation of [concept]: [your explanation]. Identify any errors, gaps or vague statements. For each one, ask me a question that would help me fix it myself, instead of correcting it for me.
```

## P1.15 Practice Problem Generator

```text
Create three practice problems on [topic] at the level of an undergraduate financial modeling course, each with realistic but clearly fictional company data. Give me only the problems. I will ask for the solutions after I have attempted them.
```

## P1.16 Show Your Sources Prompt

```text
For every figure in your previous answer, give the exact source: document, page, and the statement or note. For any figure you cannot tie to the attached documents, mark it "unverified" and explain where it came from.
```

## P1.17 Audit This Output Prompt

```text
Review the following analysis as a skeptical reviewer would: [paste the analysis]. Check (1) whether each figure is consistent with the others, (2) whether the formulas are standard and correctly applied, (3) whether the balance sheet and cash flow identities hold, and (4) whether any conclusion goes beyond the evidence. List each issue with its location and severity. Do not fix the issues; I will.
```

## P1.18 Ethics Scenario Prompt

```text
Present me with a realistic scenario in which a junior financial analyst uses an AI tool and faces an ethical choice involving confidentiality, accuracy or disclosure. Do not tell me the answer. Ask me what I would do and why, then challenge my reasoning with one counterargument and one relevant professional rule or principle.
```
