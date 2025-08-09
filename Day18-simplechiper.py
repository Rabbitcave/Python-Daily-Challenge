import streamlit as st

st.set_page_config(page_title="🔁 Letter Shifter", page_icon="🔤", layout="centered")

st.title("🔤 Shift Letters by +1")
st.markdown("Enter a word or sentence and watch every letter **move forward by 1 place in the alphabet**! 🎩✨")

# Function to shift a character
def shift_letter(c):
    if c.isalpha():
        if c.islower():
            return chr((ord(c) - 97 + 1) % 26 + 97)
        else:
            return chr((ord(c) - 65 + 1) % 26 + 65)
    else:
        return c

# Input from user
text = st.text_input("📝 Enter your word or sentence:")

# Process and display
if text:
    shifted_text = ''.join([shift_letter(char) for char in text])

    st.markdown("---")
    st.markdown("### 🔁 Shifted Output:")
    st.markdown(f"<h2 style='text-align: center; color: #ff4b4b;'>{shifted_text}</h2>", unsafe_allow_html=True)
    st.markdown("---")

    st.info("✅ Letters shifted by one position. Z → A and z → a. Non-letters stay unchanged!")

# Footer
st.caption("🔐 This is a fun Caesar Cipher encoder (shift +1). Try names, phrases, or codes!")
