# Task 8 — Receipts, Refunds & Reconciliation

Data Analyst · Week 3 · Phase 2

## Objective
A decision-focused dashboard for receipts, refunds, payment failures and gateway reconciliation.

## What the evaluator can verify
- Successful payments and receipt coverage
- Refund status and refund amount
- Payment failures by reason
- Internal amount vs gateway amount mismatches
- Freshness and basic data-quality checks
- Source records behind the metrics

## Data
`data/payment_events.csv` is a deliberately varied demo/sample dataset. It contains successful payments, failures, declined payments, receipt failures, full and partial refunds, pending refunds, gateway amount differences, duplicate transaction IDs and missing values.

It contains no real customer PII and is clearly labelled as demo data.

## Run
```bash
pip install -r requirements.txt
streamlit run app/app.py
```

## Evaluation mapping
- **50:** core refund/failure dashboard, receipts and reconciliation
- **20:** varied sample data + quality checks
- **15:** live source/freshness evidence
- **15:** edge cases and exception handling

## 2-minute demo
1. Start with the KPI cards.
2. Show receipt coverage and receipt exceptions.
3. Show failure reasons.
4. Show refund status and amounts.
5. Open reconciliation exceptions.
6. Finish with data-quality checks and source records.
