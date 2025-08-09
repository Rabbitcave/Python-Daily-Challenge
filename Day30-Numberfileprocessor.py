import streamlit as st

# --- Functions ---
def read_numbers_from_text(text: str):
    """Extracts numbers from a text string."""
    numbers = []
    for token in text.replace(",", " ").split():
        try:
            numbers.append(float(token))
        except ValueError:
            pass  # Ignore non-numeric tokens
    return numbers

def calculate_sum_and_avg(numbers):
    """Calculates sum and average of a list of numbers."""
    total_sum = sum(numbers)
    avg = total_sum / len(numbers) if numbers else 0
    return total_sum, avg

# --- Streamlit UI Setup ---
st.set_page_config(page_title="Number File Analyzer", page_icon="🔢", layout="centered")

st.title("🔢 Number File Analyzer")
st.write("Upload a `.txt` file with numbers to calculate their **Sum** and **Average**.")

uploaded_file = st.file_uploader("📂 Upload your text file", type=["txt"])

if uploaded_file is not None:
    # Read the file content
    file_content = uploaded_file.read().decode("utf-8")
    
    # Extract numbers
    numbers = read_numbers_from_text(file_content)
    
    if numbers:
        # Calculate results
        total_sum, avg = calculate_sum_and_avg(numbers)
        
        # Display results in columns
        col1, col2 = st.columns(2)
        with col1:
            st.success(f"➕ **Sum:** {total_sum:.2f}")
        with col2:
            st.info(f"📏 **Average:** {avg:.2f}")
        
        # Divider
        st.markdown("---")
        
        # Preview numbers
        st.subheader("📖 Numbers in File")
        st.code(", ".join(map(str, numbers)), language="text")
    else:
        st.error("❌ No valid numbers found in the file.")
else:
    st.warning("⚠ Please upload a `.txt` file to start analysis.")
