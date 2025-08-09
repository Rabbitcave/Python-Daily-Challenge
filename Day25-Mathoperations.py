import streamlit as st
import math

# --- Functions ---
def factorial_num(n: int) -> int:
    return math.factorial(n)

def power_num(base: float, exp: float) -> float:
    return math.pow(base, exp)

def sqrt_num(n: float) -> float:
    if n < 0:
        return None
    return math.sqrt(n)

# --- Streamlit UI Setup ---
st.set_page_config(page_title="Math Wizard", page_icon="🧮", layout="centered")

st.title("🧮 Math Wizard")
st.write("Perform **Factorial**, **Power**, and **Square Root** calculations in style!")

# --- Tabs for each function ---
tab1, tab2, tab3 = st.tabs(["📊 Factorial", "⚡ Power", "📐 Square Root"])

# --- Factorial Tab ---
with tab1:
    st.subheader("📊 Factorial Calculator")
    num = st.number_input("Enter a non-negative integer", min_value=0, step=1)
    if st.button("Calculate Factorial"):
        result = factorial_num(num)
        st.success(f"✅ Factorial of {num} is **{result}**")

# --- Power Tab ---
with tab2:
    st.subheader("⚡ Power Calculator")
    base = st.number_input("Enter Base", value=2.0)
    exp = st.number_input("Enter Exponent", value=3.0)
    if st.button("Calculate Power"):
        result = power_num(base, exp)
        st.info(f"⚡ {base} raised to the power {exp} = **{result}**")

# --- Square Root Tab ---
with tab3:
    st.subheader("📐 Square Root Calculator")
    num_sqrt = st.number_input("Enter a number", value=16.0)
    if st.button("Calculate Square Root"):
        result = sqrt_num(num_sqrt)
        if result is None:
            st.error("❌ Square root of negative numbers is not real.")
        else:
            st.warning(f"📐 Square root of {num_sqrt} = **{result}**")
