import streamlit as st
from PIL import Image

st.title("Welcome to the User Profile Builder")

with st.sidebar:
    interest = st.radio("Are you interested in sharing your profile?", ("Yes", "No"))

    if interest == "Yes":
        image = st.file_uploader("Upload a profile image", type=["jpg", "png", "jpeg"])
        st.markdown("Limit 200MB per file • JPG, PNG, JPEG")

        st.subheader("Enter Your Details")
        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        bio = st.text_area("Short Bio")

        generate = st.button("Generate Profile")
    else:
        st.subheader("Enter Your Details")
        name = st.text_input("Full Name", key="no_name")
        email = st.text_input("Email Address", key="no_email")
        bio = st.text_area("Short Bio", key="no_bio")

        generate = st.button("Generate Info")

if generate:
    if name and email:
        st.success("Profile Information Saved!")

        if interest == "Yes" and image:
            st.image(Image.open(image), width=150)

        st.markdown(f"### {name}")
        st.markdown(f"{email}")
        st.info(f"{bio}")
    else:
        st.warning("Please fill in all the required fields.")
