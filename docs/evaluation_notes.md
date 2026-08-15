# Evaluation Notes

## 50 marks — Core
Dedicated receipt, refund, failure and reconciliation sections.

## 20 marks — Data quality
The dataset is intentionally varied rather than a happy path. It contains exceptions and duplicate transaction IDs.

## 15 marks — Live verification
The app exposes row count, latest event, freshness and source records.

## 15 marks — Edge cases
Receipt failure, partial refund, pending refund, declined payment, gateway mismatch, duplicate transaction ID and missing values are visible.

## Demo wording
“These figures are calculated directly from the payment event file. The reconciliation table is the action list: these are records where our amount and the gateway amount do not agree.”
