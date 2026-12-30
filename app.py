import streamlit as st

# MUST BE FIRST
st.set_page_config(page_title="Fraud Job Detector", layout="wide")

# Load CSS
def load_css():
    try:
        with open("assets/style.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except:
        pass

load_css()

# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "page" not in st.session_state:
    st.session_state.page = "Login"

# Sidebar navigation
menu = ["Login", "Home", "Detector"]

choice = st.sidebar.selectbox(
    "Navigation",
    menu,
    index=menu.index(st.session_state.page)
)

st.session_state.page = choice

# Routing
if choice == "Login":
    from pages.login import show_login
    show_login()

elif choice == "Home":
    if st.session_state.logged_in:
        from pages.home import show_home
        show_home()
    else:
        st.warning(" Please login first")

elif choice == "Detector":
    if st.session_state.logged_in:
        from pages.detector import show_detector
        show_detector()
    else:
        st.warning(" Please login first")