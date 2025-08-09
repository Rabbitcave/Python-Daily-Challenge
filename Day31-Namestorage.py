import streamlit as st
import os

# --- File to store names ---
FILE_PATH = "names.txt"

# --- Functions ---
def save_name_to_file(name):
    """Append a name to the file."""
    with open(FILE_PATH, "a", encoding="utf-8") as f:
        f.write(name + "\n")

def read_names_from_file():
    """Read all names from the file."""
    if not os.path.exists(FILE_PATH):
        return []
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

# --- Streamlit Page Setup ---
st.set_page_config(page_title="Name Saver", page_icon="📜", layout="centered")

st.title("📜 Name Saver")
st.write("Save names to a file and read them back instantly.")

# --- Input Form ---
st.subheader("✍ Add a New Name")
name_input = st.text_input("Enter a name", placeholder="Type a name here...")

col1, col2 = st.columns(2)
with col1:
    if st.button("💾 Save Name"):
        if name_input.strip():
            save_name_to_file(name_input.strip())
            st.success(f"✅ '{name_input}' saved successfully!")
        else:
            st.error("❌ Please enter a valid name.")

with col2:
    if st.button("📖 Show All Names"):
        names = read_names_from_file()
        if names:
            st.subheader("📋 Saved Names")
            for idx, name in enumerate(names, start=1):
                st.markdown(f"**{idx}.** {name}")
        else:
            st.warning("⚠ No names saved yet.")
