import streamlit as st
import pandas as pd
import os

FILE = "users.csv"

def load_users():
    if os.path.exists(FILE):
        return pd.read_csv(FILE)
    return pd.DataFrame(columns=["username", "password"])

def save_user(username, password):
    users = load_users()

    if username in users["username"].values:
        return False

    users.loc[len(users)] = [username, password]
    users.to_csv(FILE, index=False)
    return True

def login_user(username, password):
    users = load_users()

    match = users[
        (users["username"] == username)
        & (users["password"] == password)
    ]

    return len(match) > 0

def auth_page():

    st.title("💳 Credit Scoring System")

    tab1, tab2 = st.tabs(["Login", "Sign Up"])

    # LOGIN
    with tab1:

        username = st.text_input("Username", key="login_user")
        password = st.text_input(
            "Password",
            type="password",
            key="login_pass"
        )

        if st.button("Login"):

            if login_user(username, password):

                st.session_state.logged_in = True
                st.session_state.user_name = username
                st.rerun()

            else:
                st.error("Invalid Username or Password")

    # SIGNUP
    with tab2:

        new_user = st.text_input(
            "Create Username",
            key="signup_user"
        )

        new_pass = st.text_input(
            "Create Password",
            type="password",
            key="signup_pass"
        )

        confirm = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_pass"
        )

        if st.button("Sign Up"):

            if not new_user or not new_pass:
                st.error("Fill all fields")

            elif new_pass != confirm:
                st.error("Passwords do not match")

            else:

                if save_user(new_user, new_pass):
                    st.success("Account Created Successfully!")
                else:
                    st.warning("Username already exists")