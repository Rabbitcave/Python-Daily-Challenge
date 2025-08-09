import streamlit as st
import time
import re

st.set_page_config(page_title="Email Username Extractor", page_icon="📧", layout="centered")

st.title("📧 Email Username Extractor")
st.markdown("Enter your email and let’s pull out the **username** — that’s the part before the `@` symbol. ✂️✨")

# Input from user
email = st.text_input("✉️ Enter your email address:")

# Validate and extract
if email:
    with st.spinner("🔍 Extracting username..."):
        time.sleep(1)

        # Email validation (basic)
        if re.match(r"^[^@]+@[^@]+\.[^@]+$", email):
            username = email.split('@')[0]

            st.markdown("---")
            st.markdown("### 🧙‍♂️ Here's your username:")
            st.markdown(f"<h2 style='text-align: center; color: green;'>{username}</h2>", unsafe_allow_html=True)
            st.markdown("---")

            st.success("✅ Done! That's the part before the '@'.")
        else:
            st.error("❌ Invalid email format. Please check and try again.")

# Footer note
st.caption("🔐 We don’t store your email. This is just a fun little tool.")
