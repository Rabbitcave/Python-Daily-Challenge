import streamlit as st
from datetime import datetime

# Page Config
st.set_page_config(
    page_title="Personalized Message Creator",
    page_icon="🎨",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Styling
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(to right, #ffecd2, #fcb69f);
        color: #333333;
        font-family: 'Arial', sans-serif;
    }
    .title {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        color: #ffffff;
        text-shadow: 2px 2px 4px #00000033;
    }
    .subtitle {
        text-align: center;
        font-size: 20px;
        margin-bottom: 20px;
        color: #444444;
    }
    .message-box {
        padding: 20px;
        border-radius: 12px;
        background-color: rgba(255,255,255,0.8);
        text-align: center;
        font-size: 20px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
        margin-top: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Title
st.markdown("<div class='title'>🎨 Personalized Message Creator 🎉</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Fill in the details below to receive your special message!</div>", unsafe_allow_html=True)

# Input Fields
name = st.text_input("👤 Enter your name:")
age = st.number_input("🎂 Enter your age:", min_value=0, max_value=120, step=1)
fav_color = st.color_picker("🎨 Pick your favorite color:")

# Button & Output
if st.button("✨ Create Message"):
    if name and age > 0:
        # Age category
        if age <= 12:
            category = "a playful child"
        elif age <= 19:
            category = "a vibrant teenager"
        elif age <= 59:
            category = "an amazing adult"
        else:
            category = "a wise senior"

        current_year = datetime.now().year
        birth_year = current_year - age

        # Personalized message
        message = f"Hello {name}! 🌟 You are {category} born in {birth_year}. Your favorite color makes life more beautiful!"
        
        st.markdown(
            f"<div class='message-box' style='border: 4px solid {fav_color}; color: {fav_color};'>{message}</div>",
            unsafe_allow_html=True
        )
    else:
        st.warning("⚠ Please enter your name and a valid age.")
