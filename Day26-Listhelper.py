import streamlit as st

# --- Functions ---
def find_max(numbers):
    return max(numbers)

def find_min(numbers):
    return min(numbers)

def find_sum(numbers):
    return sum(numbers)

def find_avg(numbers):
    return sum(numbers) / len(numbers) if numbers else 0

# --- Streamlit Page Config ---
st.set_page_config(page_title="List Analyzer", page_icon="📊", layout="centered")

st.title("📊 List Analyzer")
st.write("Enter a list of numbers and find the **Max**, **Min**, **Sum**, and **Average** with style!")

# --- Input Section ---
user_input = st.text_area(
    "Enter numbers separated by commas (e.g., 10, 20, 30)",
    placeholder="Type your numbers here..."
)

if st.button("Analyze List"):
    try:
        # Convert input string to list of floats
        numbers = [float(x.strip()) for x in user_input.split(",") if x.strip()]

        if not numbers:
            st.warning("⚠ Please enter at least one number.")
        else:
            # --- Display Results in Columns ---
            col1, col2 = st.columns(2)
            col3, col4 = st.columns(2)

            with col1:
                st.markdown("### 🏆 Maximum")
                st.success(f"**{find_max(numbers)}**")

            with col2:
                st.markdown("### 📉 Minimum")
                st.error(f"**{find_min(numbers)}**")

            with col3:
                st.markdown("### ➕ Sum")
                st.info(f"**{find_sum(numbers)}**")

            with col4:
                st.markdown("### 📏 Average")
                st.warning(f"**{find_avg(numbers):.2f}**")

    except ValueError:
        st.error("❌ Please enter only numbers separated by commas.")
