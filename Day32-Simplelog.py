import streamlit as st
import os
from datetime import datetime

# --- File to store log ---
LOG_FILE = "daily_log.txt"

# --- Functions ---
def log_activity(activity: str):
    """Append activity with timestamp to log file."""
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {activity}\n")

def read_log():
    """Read all activities from log file."""
    if not os.path.exists(LOG_FILE):
        return []
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

# --- Streamlit Page Setup ---
st.set_page_config(page_title="Daily Activity Logger", page_icon="📝", layout="centered")

st.title("📝 Daily Activity Logger")
st.write("Log your daily activities with timestamps and view them anytime.")

# --- Input Activity ---
st.subheader("✍ Add a New Activity")
activity_input = st.text_area("What did you do today?", placeholder="Type your activity here...")

col1, col2 = st.columns(2)
with col1:
    if st.button("💾 Save Activity"):
        if activity_input.strip():
            log_activity(activity_input.strip())
            st.success("✅ Activity saved successfully!")
        else:
            st.error("❌ Please enter an activity.")

with col2:
    if st.button("📖 Show Activity Log"):
        log_entries = read_log()
        if log_entries:
            st.subheader("📋 Your Activity Timeline")
            for entry in reversed(log_entries):
                st.markdown(f"🕒 {entry}")
        else:
            st.warning("⚠ No activities logged yet.")
