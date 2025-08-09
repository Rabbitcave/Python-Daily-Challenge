import streamlit as st

# --- Helper functions ---
def is_positive(n: int) -> bool:
    return n > 0

def is_even(n: int) -> bool:
    return n % 2 == 0

def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

# --- Streamlit UI ---
st.title("Number Checker")
st.write("Enter a number to check if it's positive, even, and prime.")

number = st.number_input("Enter a number", step=1, format="%d")

if st.button("Check"):
    st.write(f"**Number entered:** {number}")

    st.write(f"✅ Positive: {is_positive(number)}")
    st.write(f"✅ Even: {is_even(number)}")
    st.write(f"✅ Prime: {is_prime(number)}")
