import os

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Evaluation & Monitoring Dashboard")

LOG_FILE = "logs/usage_logs.csv"

if not os.path.exists(LOG_FILE):

    st.info("No usage logs found yet.")

    st.stop()

df = pd.read_csv(LOG_FILE)

df["Timestamp"] = pd.to_datetime(
    df["Timestamp"],
    errors="coerce",
)
# --------------------------------------------------
# Dashboard Filters
# --------------------------------------------------

st.subheader("🔎 Filters")

filter_col1, filter_col2, filter_col3 = st.columns(3)

with filter_col1:
    selected_mode = st.selectbox(
        "Mode",
        ["All", "study", "tutor"],
    )

with filter_col2:
    selected_confidence = st.selectbox(
        "Confidence",
        ["All", "High", "Medium", "Low"],
    )

with filter_col3:
    selected_guardrail = st.selectbox(
        "Guardrail Status",
        ["All", "Triggered", "Not Triggered"],
    )
filtered_df = df.copy()

if selected_mode != "All":
    filtered_df = filtered_df[
        filtered_df["Mode"].str.lower() == selected_mode
    ]
if selected_confidence != "All":
    filtered_df = filtered_df[
        filtered_df["Confidence"] == selected_confidence
    ]
filtered_df["Guardrail Status"] = (
    filtered_df["Guardrail Triggered"]
    .astype(str)
    .str.strip()
    .str.lower()
    .map({
        "true": "Triggered",
        "false": "Not Triggered",
    })
    .fillna("Unknown")
)

if selected_guardrail != "All":
    filtered_df = filtered_df[
        filtered_df["Guardrail Status"] == selected_guardrail
    ]
st.caption(
    f"Showing {len(filtered_df)} of {len(df)} requests"
)

# --------------------------------------------------
# Clean numeric columns
# --------------------------------------------------

numeric_columns = [
    "Latency (sec)",
    "Prompt Tokens",
    "Completion Tokens",
    "Total Tokens",
    "Estimated Cost ($)",
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce",
    ).fillna(0)

# --------------------------------------------------
# KPI calculations
# --------------------------------------------------

total_requests = len(filtered_df)

average_latency = filtered_df["Latency (sec)"].mean()

total_tokens = int(filtered_df["Total Tokens"].sum())

total_cost = filtered_df["Estimated Cost ($)"].sum()

# --------------------------------------------------
# KPI cards
# --------------------------------------------------
# Calculate KPIs
total_requests = len(filtered_df)
average_latency = filtered_df["Latency (sec)"].mean()
total_tokens = int(filtered_df["Total Tokens"].sum())
total_cost = filtered_df["Estimated Cost ($)"].sum()

# Format values
latency_text = (
    f"{average_latency:.2f} sec"
    if total_requests > 0
    else "N/A"
)

cost_text = (
    f"${total_cost:.4f}"
    if total_requests > 0
    else "$0.0000"
)

# KPI cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Requests", f"{total_requests:,}")

with col2:
    st.metric("Average Latency", latency_text)

with col3:
    st.metric("Total Tokens", f"{total_tokens:,}")

with col4:
    st.metric("Estimated Cost", cost_text)
st.divider()

# --------------------------------------------------
# Monitoring Charts
# --------------------------------------------------

st.subheader("📈 Performance Trends")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown("#### Latency Over Time")

    latency_data = (
        filtered_df.dropna(subset=["Timestamp"])
        .sort_values("Timestamp")
        .set_index("Timestamp")[["Latency (sec)"]]
    )
    if not latency_data.empty:
        st.line_chart(latency_data)
    else:
        st.info("No valid latency data available.")

with chart_col2:
    st.markdown("#### Token Usage Over Time")

    token_data = (
        filtered_df.dropna(subset=["Timestamp"])
        .sort_values("Timestamp")
        .set_index("Timestamp")[
            [
                "Prompt Tokens",
                "Completion Tokens",
                "Total Tokens",
            ]
        ]
    )

    if not token_data.empty:
        st.line_chart(token_data)
    else:
        st.info("No valid token data available.")

st.divider()


# --------------------------------------------------
# Quality and Safety Monitoring
# --------------------------------------------------

st.subheader("🧪 Quality & Safety")

quality_col1, quality_col2, quality_col3 = st.columns(3)

# Confidence distribution
with quality_col1:
    st.markdown("#### Confidence Distribution")

    confidence_counts = (
        filtered_df["Confidence"]
        .fillna("Unknown")
        .value_counts()
    )

    if not confidence_counts.empty:
        st.bar_chart(confidence_counts)
    else:
        st.info("No confidence data available.")

# Guardrail rate
with quality_col2:
    st.markdown("#### Guardrail Status")

    guardrail_series = (
        filtered_df["Guardrail Triggered"]
        .astype(str)
        .str.strip()
        .str.lower()
        .map({
            "true": "Triggered",
            "false": "Not Triggered",
        })
        .fillna("Unknown")
    )

    guardrail_counts = guardrail_series.value_counts()

    if not guardrail_counts.empty:
        st.bar_chart(guardrail_counts)
    else:
        st.info("No guardrail data available.")

# Mode usage
with quality_col3:
    st.markdown("#### Mode Usage")

    mode_counts = (
        filtered_df["Mode"]
        .fillna("Unknown")
        .value_counts()
    )

    if not mode_counts.empty:
        st.bar_chart(mode_counts)
    else:
        st.info("No mode data available.")

st.divider()

high_confidence_rate = (
    (filtered_df["Confidence"] == "High").mean() * 100
)

guardrail_trigger_rate = (
    (guardrail_series == "Triggered").mean() * 100
)

metric_col1, metric_col2 = st.columns(2)

with metric_col1:
    st.metric(
        "High Confidence Rate",
        f"{high_confidence_rate:.1f}%",
    )

with metric_col2:
    st.metric(
        "Guardrail Trigger Rate",
        f"{guardrail_trigger_rate:.1f}%",
    )

st.subheader("Recent Requests")

st.dataframe(
    filtered_df.tail(20).sort_index(ascending=False),
    use_container_width=True,
    hide_index=True,
)