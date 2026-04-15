import streamlit as st
import joblib
import pandas as pd

# Page config

st.set_page_config(page_title="🏆 Medal Predictor", layout="centered")

# Custom CSS

st.markdown(""" <style>
.main {
background-color: #0f172a;
color: white;
}
.stButton>button {
background-color: #22c55e;
color: white;
font-size: 18px;
border-radius: 10px;
padding: 10px;
} </style>
""", unsafe_allow_html=True)

# Title

st.title("🏆 Olympic Medal Prediction App")
st.markdown("### Predict medal type using ML 🚀")

# Load model

model = joblib.load("model.pkl")

# Inputs

st.subheader("Enter Athlete Details")

city = st.selectbox("City", ["London", "Beijing", "Rio", "Athens"])
sport = st.selectbox("Sport", ["Athletics", "Swimming", "Boxing"])
gender = st.selectbox("Gender", ["Men", "Women"])
year = st.slider("Year", 2000, 2020, 2012)

discipline = st.number_input("Discipline (encoded)", min_value=0)
country = st.number_input("Country (encoded)", min_value=0)
event = st.number_input("Event (encoded)", min_value=0)

# Encoding maps (IMPORTANT: match training encoding)

city_map = {"London": 0, "Beijing": 1, "Rio": 2, "Athens": 3}
sport_map = {"Athletics": 0, "Swimming": 1, "Boxing": 2}
gender_map = {"Men": 0, "Women": 1}

# Prediction

if st.button("🎯 Predict Medal"):
    input_data = pd.DataFrame([[
    year,
    city_map[city],
    sport_map[sport],
    discipline,
    country,
    gender_map[gender],
    event
    ]], columns=['Year','City','Sport','Discipline','Country','Gender','Event'])

   
    prediction = model.predict(input_data)[0]

    medal_map = {0: "🥇 Gold", 1: "🥈 Silver", 2: "🥉 Bronze"}

    st.success(f"Predicted Medal: {medal_map.get(prediction, prediction)}")

# Sidebar

st.sidebar.title("About")
st.sidebar.info("This app predicts Olympic medals using Machine Learning.")
