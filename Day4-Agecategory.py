import streamlit as st
from datetime import date

# --- Page Config ---
st.set_page_config(page_title="Age Category Checker", page_icon="🎯", layout="centered")

# --- Title ---
st.markdown("<h1 style='text-align:center; color:#FF5733;'>🎯 Age Category Checker</h1>", unsafe_allow_html=True)
st.write("Find out if you're a **Child, Teenager, Adult, or Senior** in a fun way! 🎉")

# --- Age Input ---
birth_year = st.number_input("📅 Enter your birth year:", min_value=1900, max_value=date.today().year, step=1)

# --- Calculate Age ---
current_year = date.today().year
age = current_year - birth_year

# --- Display Age & Category ---
if st.button("Check Category"):
    if birth_year > current_year:
        st.error("🚨 Birth year cannot be in the future!")
    else:
        st.success(f"🎂 You are **{age} years old**.")

        # Determine category
        if age < 13:
            st.markdown("<h3 style='color:#1E90FF;'>🧒 You are a Child! Enjoy your playful days! 🎈</h3>", unsafe_allow_html=True)
        elif 13 <= age < 20:
            st.markdown("<h3 style='color:#FF69B4;'>🧑 You are a Teenager! The world is full of opportunities! 🌟</h3>", unsafe_allow_html=True)
        elif 20 <= age < 60:
            st.markdown("<h3 style='color:#28A745;'>👨‍💼 You are an Adult! Time to shine and achieve big dreams! 🚀</h3>", unsafe_allow_html=True)
        else:
            st.markdown("<h3 style='color:#FFD700;'>👴 You are a Senior! A treasure of wisdom and experience! 📚</h3>", unsafe_allow_html=True)

# --- Footer ---
st.markdown("<hr><p style='text-align:center;'>💡 Tip: Age is just a number, but wisdom is priceless!</p>", unsafe_allow_html=True)
