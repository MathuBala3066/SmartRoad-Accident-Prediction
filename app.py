import streamlit as st
from database import (
    register_user,
    login_user,
    get_prediction,
    save_prediction
)
from ai_helper import get_ai_suggestion

st.set_page_config(page_title="Smart Road", page_icon="🚗")

# Session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "email" not in st.session_state:
    st.session_state.email = ""

if "username" not in st.session_state:
    st.session_state.username = ""

st.title("🚗 Smart Road Accident Prediction")

menu = st.sidebar.selectbox("Menu", ["Login", "Register"])

# ---------------- Register ---------------- #

if menu == "Register":

    username = st.text_input("Username")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register"):

        register_user(username, email, password)
        st.success("Registration Successful")

# ---------------- Login ---------------- #

else:

    # Login form only if user not logged in
    if not st.session_state.logged_in:

        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            user = login_user(email, password)

            if user:

                st.session_state.logged_in = True
                st.session_state.email = email
                st.session_state.username = user[1]

                st.rerun()

            else:
                st.error("Invalid Login")

    # After login
    else:

        st.success("Login Successful")
        st.write(f"Welcome {st.session_state.username} 👋")

        if st.sidebar.button("Logout"):

            st.session_state.logged_in = False
            st.session_state.email = ""
            st.session_state.username = ""
            st.rerun()

        st.header("Accident_Prediction")

        weather = st.selectbox("Weather",
                               ["Sunny","Rainy","Fog","Cloudy"])

        traffic = st.selectbox("Traffic",
                               ["Low","Medium","High"])

        speed = st.number_input("Speed",0,200)

        road = st.selectbox("Road",
                            ["Highway","City","Village"])

        time = st.selectbox("Time",
                            ["Morning","Afternoon","Evening","Night"])

        if st.button("Predict"):

            prediction = get_prediction(
                weather,
                traffic,
                speed,
                road,
                time
            )

            save_prediction(
                st.session_state.email,
                weather,
                traffic,
                speed,
                road,
                time,
                prediction
            )

            st.success(f"Prediction : {prediction}")

            answer = get_ai_suggestion(prediction)

            st.subheader("AI Recommendation")

            st.write(answer)