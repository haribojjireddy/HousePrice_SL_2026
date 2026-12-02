import streamlit as st

st.title('This is my first application')

name = st.text_input("enter your name")
number = st.text_input("renter your mobilenumber")
address = st.text_input("enter your address")

if st.button("successfully registered"):
    st.success("registered")
    st.write(name,number,address)
