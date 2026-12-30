import streamlit as st

def show_home():

    st.title(" Home Page")

    st.markdown("""
    ## Welcome to Fraudulent Job Detection System

    ✔ Detect Fake Job Posts  
    ✔ Analyze Job Description  
    ✔ Scan Job Images  

    ---
    """)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Go to Detector"):
            st.session_state.page = "Detector"
            st.rerun()

    with col2:
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.page = "Login"
            st.rerun()