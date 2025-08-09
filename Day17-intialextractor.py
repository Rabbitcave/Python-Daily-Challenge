import streamlit as st

st.set_page_config(page_title="Name Initial Extractor", page_icon="🆔", layout="centered")

st.title("🧠 Name Initial Extractor")
st.markdown("Enter your **full name** and get your **initials** in a flash! 💫")

# Input full name
full_name = st.text_input("✍️ Enter your full name (e.g., John Ronald Reuel Tolkien):")

# Function to extract initials
def get_initials(name):
    words = name.strip().split()
    initials = ''.join([word[0].upper() for word in words if word])
    return initials

# Display result creatively
if full_name:
    initials = get_initials(full_name)

    st.markdown("---")
    st.markdown(f"### 🎉 Your initials are:")
    st.markdown(f"<h1 style='text-align: center; color: teal;'>{initials}</h1>", unsafe_allow_html=True)
    st.markdown("---")

    # Add a little fun
    if len(initials) == 2:
        st.success("Nice and classic! Just like a superhero 🦸‍♂️")
    elif len(initials) > 2:
        st.info("Wow! You’ve got a majestic name 💫")
    else:
        st.warning("Hmm... that’s a short one!")

# Footer
st.markdown("🔁 Refresh or change name to extract new initials!")
