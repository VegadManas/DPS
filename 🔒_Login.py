import streamlit as st

st.set_page_config(page_title="Login & Register", page_icon="🔒")

# Simple in-memory user store using session state
if 'users' not in st.session_state:
    st.session_state.users = {}  # {email: {'password': ..., 'handle': ...}}

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

if 'current_user' not in st.session_state:
    st.session_state.current_user = None

# Sidebar
st.sidebar.title("Our Community App")

choice = st.sidebar.selectbox('Login/Signup', ['Login', 'Sign Up'])
email = st.sidebar.text_input('Email')
password = st.sidebar.text_input('Password', type='password')

if choice == 'Sign Up':
    handle = st.sidebar.text_input("Handle Name", value='Default')
    submit = st.sidebar.button("Create my account 🔐")

    if submit:
        if not email or not password:
            st.error("Please enter both email and password.")
        elif email in st.session_state.users:
            st.error("An account with this email already exists.")
        else:
            st.session_state.users[email] = {'password': password, 'handle': handle}
            st.success("Your account has been created successfully!")
            st.balloons()

if choice == 'Login':
    login = st.sidebar.button("Login 🔐")

    if login:
        if not email or not password:
            st.error("Please enter both email and password.")
        elif email not in st.session_state.users:
            st.error("No account found with this email.")
        elif st.session_state.users[email]['password'] != password:
            st.error("Incorrect password.")
        else:
            st.session_state.logged_in = True
            st.session_state.current_user = email
            st.success(f"Logged in successfully as {st.session_state.users[email]['handle']}!")

# Main section
st.title("Welcome to the Diabetes Prediction System!")
st.header("About DPS:")
st.write("Our system helps predict the likelihood of an individual having diabetes based on various health factors.")
st.write("By analyzing data such as glucose levels, blood pressure, BMI, and other health metrics, we provide predictions to aid in early diagnosis and management of diabetes.")