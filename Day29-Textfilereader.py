import streamlit as st

# --- Functions ---
def count_lines_and_words(text: str):
    lines = text.strip().split("\n")
    total_lines = len(lines)
    total_words = len(text.split())
    return total_lines, total_words

# --- Streamlit UI Setup ---
st.set_page_config(page_title="Text File Analyzer", page_icon="📄", layout="centered")

st.title("📄 Text File Analyzer")
st.write("Upload a `.txt` file to see **total lines**, **total words**, and a preview.")

uploaded_file = st.file_uploader("📂 Upload your text file", type=["txt"])

if uploaded_file is not None:
    # Read the file content
    file_content = uploaded_file.read().decode("utf-8")
    
    # Count lines & words
    total_lines, total_words = count_lines_and_words(file_content)
    
    # Display results
    col1, col2 = st.columns(2)
    with col1:
        st.success(f"📏 **Total Lines:** {total_lines}")
    with col2:
        st.info(f"📝 **Total Words:** {total_words}")
    
    st.markdown("---")
    st.subheader("📖 File Preview")
    st.text_area("Preview", file_content, height=200)
else:
    st.warning("⚠ Please upload a `.txt` file to start analysis.")
