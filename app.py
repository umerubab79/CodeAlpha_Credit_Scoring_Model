import streamlit as st
import pandas as pd
import joblib
from login import auth_page

# Page Config sabse pehle
st.set_page_config(
    page_title="Credit Scoring Model",
    page_icon="💳"
)

# CSS
st.markdown("""
<style>

.stApp{
    background-color:#FFF8F0;
}

.main-title{
    text-align:center;
    color:#D97757;
}

div.stButton > button{
    background-color:#D97757;
    color:white;
}

</style>
""", unsafe_allow_html=True)

# Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Login Page
if not st.session_state.logged_in:
    auth_page()
    st.stop()

# Model Load
model = joblib.load("credit_scoring_model.pkl")

# Sidebar
with st.sidebar:

    st.write(
        f"👋 Welcome {st.session_state.user_name}"
    )

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

# Main Page
st.title("💳 Credit Scoring Model")
st.write("Predict whether a loan applicant is High Risk or Low Risk")
st.info("Model Accuracy: 92.09%")
st.success(f"Welcome {st.session_state.user_name}")
person_age = st.number_input("Age", min_value=18, max_value=100, value=25)

person_income = st.number_input("Annual Income", min_value=1000, value=50000)

person_emp_length = st.number_input(
    "Employment Length (Years)",
    min_value=0.0,
    value=2.0
)

home_ownership = st.selectbox(
    "Home Ownership",
    ["RENT", "OWN", "MORTGAGE", "OTHER"]
)

loan_intent = st.selectbox(
    "Loan Purpose",
    [
        "EDUCATION",
        "MEDICAL",
        "VENTURE",
        "PERSONAL",
        "HOMEIMPROVEMENT",
        "DEBTCONSOLIDATION"
    ]
)

loan_grade = st.selectbox(
    "Loan Grade",
    ["A", "B", "C", "D", "E", "F", "G"]
)

default_history = st.selectbox(
    "Previous Default History",
    ["N", "Y"]
)

loan_amnt = st.number_input(
    "Loan Amount",
    min_value=500,
    value=5000
)

loan_int_rate = st.number_input(
    "Interest Rate",
    min_value=1.0,
    value=10.0
)

loan_percent_income = st.number_input(
    "Loan Percent Income",
    min_value=0.0,
    value=0.20
)

cb_person_cred_hist_length = st.number_input(
    "Credit History Length",
    min_value=1,
    value=5
)

if st.button("Predict Credit Risk"):

    # Encoding
    home_map = {
        "MORTGAGE": 0,
        "OTHER": 1,
        "OWN": 2,
        "RENT": 3
    }

    intent_map = {
        "DEBTCONSOLIDATION": 0,
        "EDUCATION": 1,
        "HOMEIMPROVEMENT": 2,
        "MEDICAL": 3,
        "PERSONAL": 4,
        "VENTURE": 5
    }

    grade_map = {
        "A": 0,
        "B": 1,
        "C": 2,
        "D": 3,
        "E": 4,
        "F": 5,
        "G": 6
    }

    default_map = {
        "N": 0,
        "Y": 1
    }

    data = [[
        person_age,
        person_income,
        home_map[home_ownership],
        person_emp_length,
        intent_map[loan_intent],
        grade_map[loan_grade],
        loan_amnt,
        loan_int_rate,
        loan_percent_income,
        default_map[default_history],
        cb_person_cred_hist_length
    ]]

    prediction = model.predict(data)[0]
    probability = model.predict_proba(data)[0]

    if prediction == 1:
        st.error("⚠️ High Credit Risk")
        st.write(
            f"Risk Probability: {probability[1]*100:.2f}%"
        )
    else:
        st.success("✅ Low Credit Risk")
        st.write(
            f"Approval Confidence: {probability[0]*100:.2f}%"
        )