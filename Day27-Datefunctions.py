import streamlit as st
import datetime

# --- Functions ---
def is_leap_year(year: int) -> bool:
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def calculate_age(birth_date: datetime.date) -> int:
    today = datetime.date.today()
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age

def get_quote_by_age(age: int) -> str:
    if age < 13:
        return "🌟 You're young and full of dreams. Keep learning every day!"
    elif age < 20:
        return "🚀 Your journey is just beginning. Dream big!"
    elif age < 40:
        return "💡 Keep pushing forward and chasing your goals."
    elif age < 60:
        return "🔥 Your experience is your greatest strength. Share it!"
    else:
        return "🌈 Life is a beautiful journey. Enjoy every moment."

# --- Streamlit Page Config ---
st.set_page_config(page_title="Life Tools", page_icon="🎯", layout="centered")

st.title("🎯 Life Tools")
st.write("Check if a **year is leap**, calculate your **age**, and get an **age-based quote**.")

# --- Leap Year Checker ---
st.subheader("📅 Leap Year Checker")
year = st.number_input("Enter a year", min_value=1900, max_value=3000, step=1, value=datetime.date.today().year)
if is_leap_year(year):
    st.success(f"✅ {year} is a Leap Year!")
else:
    st.error(f"❌ {year} is not a Leap Year.")

# --- Age Calculator ---
st.subheader("🎂 Age Calculator & Quote")
dob = st.date_input(
    "Select your Date of Birth",
    min_value=datetime.date(1900, 1, 1),
    max_value=datetime.date.today()
)

age = calculate_age(dob)
st.info(f"🎉 You are **{age}** years old!")

# --- Age-based Quote ---
quote = get_quote_by_age(age)
st.markdown(f"### 💬 {quote}")
