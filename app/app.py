import pandas as pd
import streamlit as st

st.set_page_config(page_title="Task 8 | Receipts & Reconciliation", page_icon="₹", layout="wide")

DATA_PATH = "data/payment_events.csv"
df = pd.read_csv(DATA_PATH, parse_dates=["event_time"])

payments = df[df["event_type"].eq("payment")].copy()
successful = payments[payments["payment_status"].eq("success")].copy()
failures = payments[payments["payment_status"].isin(["failed", "declined"])].copy()
refunds = df[df["event_type"].eq("refund")].copy()

receipt_issued = successful["receipt_status"].eq("issued").sum()
receipt_coverage = receipt_issued / len(successful) * 100 if len(successful) else 0
failure_rate = len(failures) / len(payments) * 100 if len(payments) else 0
refund_total = refunds["refund_amount"].fillna(0).sum()

successful["difference"] = (successful["amount"] - successful["gateway_amount"]).abs()
recon_exceptions = successful[successful["difference"] > 1].copy()

duplicate_transactions = (
    df["transaction_id"].value_counts()
    .loc[lambda s: s > 1]
    .rename("event_count")
    .reset_index()
    .rename(columns={"index": "transaction_id"})
)

missing_values = int(df.isna().sum().sum())
latest_event = df["event_time"].max()
freshness_hours = max((pd.Timestamp.now() - latest_event).total_seconds() / 3600, 0)

st.title("Receipts, Refunds & Reconciliation")
st.caption("Task 8 · Refund/failure analytics · Demo dataset")

with st.sidebar:
    st.header("Data checks")
    st.write(f"Source: `{DATA_PATH}`")
    st.write(f"Rows loaded: **{len(df):,}**")
    st.write(f"Latest event: **{latest_event:%d %b %Y, %H:%M}**")
    if freshness_hours <= 72:
        st.success(f"Freshness: {freshness_hours:.1f}h")
    else:
        st.warning(f"Freshness: {freshness_hours:.1f}h")
    st.divider()
    st.write("Sample/demo data. No real customer PII.")

st.subheader("At a glance")
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Successful payments", f"{len(successful):,}")
c2.metric("Receipts issued", f"{receipt_issued:,}")
c3.metric("Receipt coverage", f"{receipt_coverage:.1f}%")
c4.metric("Payment failures", f"{len(failures):,}")
c5.metric("Refund amount", f"₹{refund_total:,.0f}")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Receipts")
    receipt_breakdown = successful["receipt_status"].value_counts().rename_axis("status").reset_index(name="payments")
    st.dataframe(receipt_breakdown, use_container_width=True, hide_index=True)
    receipt_issues = successful[successful["receipt_status"] != "issued"][
        ["transaction_id", "amount", "receipt_status", "event_time"]
    ]
    if not receipt_issues.empty:
        st.warning(f"{len(receipt_issues)} successful payment(s) do not have an issued receipt.")
        st.dataframe(receipt_issues, use_container_width=True, hide_index=True)

with right:
    st.subheader("Payment failures")
    failure_reasons = (
        failures["failure_reason"].fillna("unknown")
        .value_counts().rename_axis("failure_reason").reset_index(name="failures")
    )
    st.dataframe(failure_reasons, use_container_width=True, hide_index=True)
    st.info(f"Failure rate: {failure_rate:.1f}% of payment attempts.")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Refunds")
    refund_summary = (
        refunds.groupby("refund_status", dropna=False)
        .agg(refund_events=("event_id", "count"), refund_amount=("refund_amount", "sum"))
        .reset_index().sort_values("refund_amount", ascending=False)
    )
    st.dataframe(refund_summary, use_container_width=True, hide_index=True)

with right:
    st.subheader("Reconciliation")
    st.write("Exception threshold: **₹1** absolute difference.")
    if recon_exceptions.empty:
        st.success("No reconciliation exceptions.")
    else:
        view = recon_exceptions[["transaction_id", "amount", "gateway_amount", "difference", "event_time"]]
        view = view.rename(columns={"amount": "internal_amount"})
        st.dataframe(view.sort_values("difference", ascending=False), use_container_width=True, hide_index=True)
        st.warning(f"{len(recon_exceptions)} successful payment(s) need reconciliation review.")

st.divider()

st.subheader("Data-quality checks")
q1, q2, q3, q4 = st.columns(4)
q1.metric("Missing cells", missing_values)
q2.metric("Duplicate transaction IDs", len(duplicate_transactions))
q3.metric("Recon exceptions", len(recon_exceptions))
q4.metric("Rows loaded", len(df))

if not duplicate_transactions.empty:
    st.write("Transactions appearing more than once:")
    st.dataframe(duplicate_transactions, use_container_width=True, hide_index=True)

st.divider()

with st.expander("Inspect source records"):
    st.dataframe(df.sort_values("event_time", ascending=False), use_container_width=True, hide_index=True)

with st.expander("How the metrics are sourced"):
    st.markdown("""
- **Receipts issued:** successful payment events where `receipt_status = issued`.
- **Refunds:** rows where `event_type = refund`, grouped by `refund_status`.
- **Failures:** payment rows with `payment_status` equal to `failed` or `declined`.
- **Reconciliation:** successful payment rows where `abs(amount - gateway_amount) > ₹1`.
- **Freshness:** latest `event_time` compared with dashboard runtime.
""")
