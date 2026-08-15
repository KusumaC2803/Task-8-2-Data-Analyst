# Metric Dictionary

**Successful payments:** payment events with `event_type = payment` and `payment_status = success`.

**Receipt coverage:** receipts issued / successful payments. Decision: investigate receipt generation when coverage falls.

**Refund amount:** sum of `refund_amount` on refund events. Decision: review pending/partial refunds.

**Failure rate:** failed + declined payment events / all payment events. Decision: investigate the largest failure reasons.

**Reconciliation difference:** absolute internal amount minus gateway amount. Demo threshold is ₹1. Decision: exceptions go to payment/reconciliation review.

**Freshness:** latest event timestamp compared with dashboard runtime.
