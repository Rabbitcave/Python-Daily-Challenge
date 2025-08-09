import streamlit as st
import re

st.set_page_config(page_title="Text Analyzer", page_icon="📝", layout="centered")

st.title("📝 Paragraph Analyzer")
st.markdown("Paste your paragraph below and let's break it down into **words**, **sentences**, and **characters**! 💡")

# Input paragraph
paragraph = st.text_area("✍️ Enter your paragraph here:")

# Function to analyze text
def analyze_text(text):
    word_count = len(re.findall(r'\b\w+\b', text))
    sentence_count = len(re.findall(r'[\w\s,;:"\'-]+[.!?]', text))
    char_count = len(text)
    return word_count, sentence_count, char_count

# Process and show result
if paragraph:
    words, sentences, characters = analyze_text(paragraph)

    st.markdown("### 📊 Analysis Results:")
    col1, col2, col3 = st.columns(3)

    col1.metric(label="🟦 Words", value=words)
    col2.metric(label="🟨 Sentences", value=sentences)
    col3.metric(label="🟥 Characters", value=characters)

    st.markdown("---")
    st.success("✅ Your paragraph has been analyzed successfully!")

    st.markdown("### 📌 Tips:")
    st.markdown("- Keep your sentences short for clarity. ✂️")
    st.markdown("- Aim for strong verbs and concise words. 💪")

# Footer
st.caption("📚 Built for writers, editors, and curious minds!")
