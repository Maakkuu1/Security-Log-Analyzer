from src.detection import detect_brute_force
import streamlit as st
import pandas as pd

# Application configuration
st.set_page_config(
    page_title="Security Log Analyzer",
    page_icon="🔐",
    layout="wide"
)

# Application title
st.title("🔐 Security Log Analyzer")
st.caption("Python-based security event monitoring and analysis")

# File upload
st.sidebar.header("Log File Upload")

uploaded_file = st.sidebar.file_uploader(
    "Upload a security log CSV",
    type=["csv"]
)

# Load sample logs if no file is uploaded
if uploaded_file is not None:
    try:
        logs = pd.read_csv(uploaded_file)
    except Exception as error:
        st.error(f"Unable to read file: {error}")
        st.stop()
else:
    logs = pd.read_csv("data/sample_logs.csv")
    st.info("Currently displaying sample security logs.")

# Required columns
required_columns = [
    "timestamp",
    "source_ip",
    "username",
    "event_type"
]

# Validate columns
if not all(column in logs.columns for column in required_columns):
    st.error("Invalid log format. Required columns are missing.")
    st.stop()

# Clean and prepare data
logs = logs[required_columns].copy()

logs["timestamp"] = pd.to_datetime(
    logs["timestamp"],
    errors="coerce"
)

logs["source_ip"] = logs["source_ip"].astype("string").str.strip()
logs["username"] = logs["username"].astype("string").str.strip()

logs["event_type"] = (
    logs["event_type"]
    .astype("string")
    .str.strip()
    .str.upper()
)

# Remove invalid records
logs = logs.dropna(subset=required_columns)

if logs.empty:
    st.warning("No valid security events were found.")
    st.stop()

# Calculate statistics
total_events = len(logs)

failed_logins = len(
    logs[logs["event_type"] == "LOGIN_FAILED"]
)

successful_logins = len(
    logs[logs["event_type"] == "LOGIN_SUCCESS"]
)

unique_ips = logs["source_ip"].nunique()

# Display dashboard metrics
st.subheader("Security Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", total_events)
col2.metric("Failed Logins", failed_logins)
col3.metric("Successful Logins", successful_logins)
col4.metric("Unique IP Addresses", unique_ips)

# Display event table
st.subheader("Security Event Logs")

st.dataframe(
    logs,
    width="stretch"
)

# Event distribution
st.subheader("Event Distribution")

event_counts = logs["event_type"].value_counts()

st.bar_chart(event_counts)

# Footer
st.divider()

st.caption("Security Log Analyzer | Portfolio Project")

st.subheader("Potential Brute-Force Activity")

suspicious_ips = detect_brute_force(logs)

if suspicious_ips.empty:
    st.success("No IP addresses reached the detection threshold.")
else:
    st.warning("Potential suspicious login activity detected!")

    st.dataframe(
        suspicious_ips,
        width="stretch"
    )