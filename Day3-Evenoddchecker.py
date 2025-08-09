import streamlit as st
from datetime import datetime

# ---- Page Config ----
st.set_page_config(page_title="Even or Odd Checker", page_icon="🔢", layout="centered")

# ---- Creative Title ----
st.markdown(
    "<h1 style='text-align: center; color: #4CAF50;'>🔢 Even or Odd Checker</h1>", 
    unsafe_allow_html=True
)
st.markdown("<h4 style='text-align: center;'>Check individual numbers or a whole list at once!</h4>", unsafe_allow_html=True)
st.markdown("---")

# ---- Function to Check Even/Odd ----
def check_even_odd(num):
    return "Even ✅" if num % 2 == 0 else "Odd 🔻"

# ---- Single Number Check ----
st.subheader("🎯 Check a Single Number")
number = st.number_input("Enter a number:", value=0, step=1)
if st.button("Check Number"):
    result = check_even_odd(number)
    st.success(f"The number **{number}** is **{result}**.")

st.markdown("---")

# ---- Multiple Numbers Check ----
st.subheader("📜 Check a List of Numbers")
numbers_input = st.text_area("Enter numbers separated by commas (e.g., 2, 5, 8, 11):")

if st.button("Check List"):
    if numbers_input.strip():
        try:
            numbers_list = [int(x.strip()) for x in numbers_input.split(",")]
            results = {num: check_even_odd(num) for num in numbers_list}

            st.markdown("### 🧾 Results")
            for num, res in results.items():
                st.write(f"**{num}** → {res}")

            # Extra stats
            evens = [n for n in numbers_list if n % 2 == 0]
            odds = [n for n in numbers_list if n % 2 != 0]
            st.info(f"✅ Total Even: {len(evens)} | 🔻 Total Odd: {len(odds)}")

        except ValueError:
            st.error("⚠ Please enter valid integers only!")
    else:
        st.warning("Please enter some numbers.")

# ---- Footer ----
st.markdown("---")
st.caption(f"App generated at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Made with ❤️ in Streamlit")
