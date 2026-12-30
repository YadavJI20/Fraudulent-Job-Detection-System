import streamlit as st

def show_login():

    st.title(" Login Page")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.session_state.page = "Home"
            st.success("Login Successful ")
            st.rerun()

        else:
            st.error("Invalid Credentials ")