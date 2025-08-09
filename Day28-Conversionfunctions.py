import streamlit as st

# --- Conversion Functions ---
def feet_to_meters(feet: float) -> float:
    return feet * 0.3048

def meters_to_feet(meters: float) -> float:
    return meters / 0.3048

def pounds_to_kg(pounds: float) -> float:
    return pounds * 0.45359237

def kg_to_pounds(kg: float) -> float:
    return kg / 0.45359237

# --- Streamlit UI Setup ---
st.set_page_config(page_title="Unit Converter", page_icon="🔄", layout="centered")

st.title("🔄 Unit Converter")
st.write("Easily convert between **Feet ⇄ Meters** and **Pounds ⇄ Kilograms** with style!")

st.markdown("---")

# --- Feet to Meters ---
st.subheader("📏 Feet ⇄ Meters Converter")
col1, col2 = st.columns(2)

with col1:
    feet_value = st.number_input("Enter Feet", min_value=0.0, format="%.2f")
    if feet_value:
        meters_result = feet_to_meters(feet_value)
        st.success(f"✅ {feet_value} ft = **{meters_result:.2f} m**")

with col2:
    meters_value = st.number_input("Enter Meters", min_value=0.0, format="%.2f")
    if meters_value:
        feet_result = meters_to_feet(meters_value)
        st.info(f"📏 {meters_value} m = **{feet_result:.2f} ft**")

st.markdown("---")

# --- Pounds to Kilograms ---
st.subheader("⚖ Pounds ⇄ Kilograms Converter")
col3, col4 = st.columns(2)

with col3:
    pounds_value = st.number_input("Enter Pounds", min_value=0.0, format="%.2f")
    if pounds_value:
        kg_result = pounds_to_kg(pounds_value)
        st.success(f"✅ {pounds_value} lbs = **{kg_result:.2f} kg**")

with col4:
    kg_value = st.number_input("Enter Kilograms", min_value=0.0, format="%.2f")
    if kg_value:
        pounds_result = kg_to_pounds(kg_value)
        st.info(f"⚖ {kg_value} kg = **{pounds_result:.2f} lbs**")
