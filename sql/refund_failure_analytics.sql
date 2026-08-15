-- Receipt coverage
SELECT
    COUNT(*) AS successful_payments,
    SUM(CASE WHEN receipt_status = 'issued' THEN 1 ELSE 0 END) AS receipts_issued,
    ROUND(100.0 * SUM(CASE WHEN receipt_status = 'issued' THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0), 2) AS receipt_coverage_pct
FROM payment_events
WHERE event_type = 'payment' AND payment_status = 'success';

-- Refund summary
SELECT refund_status, COUNT(*) AS refund_events,
       SUM(refund_amount) AS refund_amount
FROM payment_events
WHERE event_type = 'refund'
GROUP BY refund_status;

-- Payment failure reasons
SELECT failure_reason, COUNT(*) AS failures
FROM payment_events
WHERE event_type = 'payment'
  AND payment_status IN ('failed', 'declined')
GROUP BY failure_reason
ORDER BY failures DESC;

-- Reconciliation exceptions
SELECT transaction_id, amount AS internal_amount, gateway_amount,
       ABS(amount - gateway_amount) AS difference
FROM payment_events
WHERE event_type = 'payment'
  AND payment_status = 'success'
  AND ABS(amount - gateway_amount) > 1
ORDER BY difference DESC;
