import streamlit as st
import re
import random
import string

# Page settings
st.set_page_config(
    page_title="Password Security Tool",
    page_icon="🔐",
    layout="centered"
)

# Title
st.title("🔐 Password Security Tool")
st.markdown("### Check password strength and generate secure passwords")
st.markdown("---")

# Sidebar
st.sidebar.title("⚙️ Navigation")
menu = st.sidebar.radio(
    "Go to",
    ["Check Password Strength", "Generate Password"]
)

# Password Strength Function
def check_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1
    if re.search("[A-Z]", password):
        score += 1
    if re.search("[0-9]", password):
        score += 1
    if re.search("[@#$%&!]", password):
        score += 1

    st.progress(score / 4)

    if score == 4:
        st.success("✅ Strong Password")
    elif score >= 2:
        st.warning("⚠️ Medium Password")
    else:
        st.error("❌ Weak Password")


# PASSWORD CHECK PAGE
if menu == "Check Password Strength":

    st.subheader("🔍 Password Strength Checker")

    password = st.text_input("Enter your password", type="password")

    if st.button("Check Strength"):

        if password == "":
            st.warning("Please enter a password")
        else:
            check_strength(password)


# PASSWORD GENERATOR PAGE
elif menu == "Generate Password":

    st.subheader("🔑 Secure Password Generator")

    length = st.slider("Select Password Length", 8, 20, 12)

    if st.button("Generate Password"):

        characters = string.ascii_letters + string.digits + "@#$%&!"

        password = ''.join(random.choice(characters) for _ in range(length))

        st.success(password)


# Footer
st.markdown("---")
st.markdown("Made with ❤️ by **Vansh Srivastava**")