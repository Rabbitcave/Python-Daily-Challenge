import streamlit as st

# --- Functions ---
def capitalize_text(text: str) -> str:
    return text.upper()

def reverse_text(text: str) -> str:
    return text[::-1]

def count_characters(text: str) -> int:
    return len(text)

# --- Streamlit UI ---
st.set_page_config(page_title="Text Tools", page_icon="📝", layout="centered")

st.title("📝 Text Tools")
st.write("Easily **capitalize**, **reverse**, and **count characters** in your text.")

# Input box
user_text = st.text_area("Enter your text here", placeholder="Type something...")

# Action buttons
col1, col2, col3 = st.columns(3)
with col1:
    capitalize_btn = st.button("🔠 Capitalize")
with col2:
    reverse_btn = st.button("🔄 Reverse")
with col3:
    count_btn = st.button("🔢 Count Characters")

st.markdown("---")

# Output section
if capitalize_btn and user_text:
    st.subheader("🔠 Capitalized Text")
    st.code(capitalize_text(user_text), language="text")

if reverse_btn and user_text:
    st.subheader("🔄 Reversed Text")
    st.code(reverse_text(user_text), language="text")

if count_btn and user_text:
    st.subheader("🔢 Character Count")
    st.success(f"Your text has **{count_characters(user_text)}** characters.")

# Empty input warning
if (capitalize_btn or reverse_btn or count_btn) and not user_text:
    st.warning("⚠ Please enter some text first.")
