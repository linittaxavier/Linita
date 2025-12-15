import streamlit as st

with st.form("form"):
    name=st.text_input("enter name:")
    age=st.text_input("enter age:")
    number=st.number_input("enter number:",step=1)
    email=st.text_input("enter email:")
    if st.form_submit_button("enter"):
        if email == "":
            st.error("please enter email..")
        else:
            st.success("Success..")
