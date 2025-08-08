import streamlit as st
st.title("Hi hello guys welcome")

import pandas as pd

data = pd.read_csv(r"C:\Users\zeena\OneDrive\Desktop\Iris.csv")
                  


st.title("hi hello ")
st.write("lets do something fun")

# st.dataframe(data)
# st.table(data)

name=st.sidebar.text_input("Enter your name")
age=st.sidebar.slider("enter the age",0,70)
sub=st.sidebar.button("submit")
if sub:
    st.write(name)
    st.write(age)
# st.checkbox("Click here")
# file=st.file_uploader("upload your file here",type=['csv','xlsx'])   

# if file:
#     df=pd.read__csv(file)
#     st.dataframe(df)
if st.checkbox("Click here"):
    
    st.subheader("Which course are you interested in?")

    
    course = st.selectbox("Choose a course:", ["--Select--", "Data Science", "CSE", "IT", "AI & ML", "Cyber Security"])

    if course != "--Select--":
        if st.button("Confirm My Interest"):
            st.balloons()
            st.success(f"🎓 Congratulations on choosing **{course}**! We'll reach out to you with the next steps.")

from PIL import Image

file=st.file_uploader("upload your file here",type=['jpg','png','jpeg'])   
if file:
    img=Image.open(file).convert('RGB')
    st.image(img)
