import streamlit as st
import joblib
import numpy as np

# Load trained model
model = joblib.load("model.pkl")

st.title("PUBG Match Placement Predictor")
st.markdown("Estimate your match finish percentile (`winPlacePerc`) using in-game stats.")

# Collect user input for the 7 features used in training
kills = st.number_input("Kills", min_value=0)
damageDealt = st.number_input("Damage Dealt", min_value=0.0)
heals = st.number_input("Heals", min_value=0)
DBNOs = st.number_input("DBNOs (Down But Not Out)", min_value=0)
assists = st.number_input("Assists", min_value=0)
killPlace = st.number_input("Kill Place", min_value=0)
matchDuration = st.number_input("Match Duration (s)", min_value=0)

# Combine all features into a NumPy array
features = np.array([[kills, damageDealt, heals, DBNOs, assists, killPlace, matchDuration]])

# Predict
if st.button("Predict Placement"):
    prediction = model.predict(features)[0]
    st.success(f"Predicted Win Placement Percentile: **{round(prediction * 100, 2)}%**")