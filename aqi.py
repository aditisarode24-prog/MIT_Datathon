import streamlit as st
import pickle
import pandas as pd

# ------------------- CONFIG -------------------
st.set_page_config(page_title="Smart AQI Dashboard", layout="wide")

# ------------------- SAFE CSS (ONLY CARDS) -------------------
st.markdown("""
<style>

/* Card style ONLY */
.card {
    background: #1f2937;
    padding: 20px;
    border-radius: 15px;
    margin: 10px 0;
    color: white;
}

/* Heading inside card */
.card h3 {
    color: white;
}

/* AQI number */
.metric {
    font-size: 45px;
    font-weight: bold;
}

/* Status colors */
.good {
    color: #22c55e;
    font-weight: bold;
}

.moderate {
    color: #facc15;
    font-weight: bold;
}

.bad {
    color: #ef4444;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# ------------------- LOAD MODEL -------------------
model = pickle.load(open("aqi_model.pkl", "rb"))

# ------------------- TITLE -------------------
st.title("🌍 Smart Air Quality Dashboard")

# ------------------- INPUT -------------------
st.subheader("Enter Pollution Values")

col1, col2 = st.columns(2)

with col1:
    pm25 = st.slider("PM2.5", 0, 500, 50)
    pm10 = st.slider("PM10", 0, 500, 80)

with col2:
    no2 = st.slider("NO2", 0, 200, 30)
    co = st.slider("CO", 0.0, 10.0, 1.0)

# ------------------- PREDICTION -------------------
if st.button("🚀 Predict AQI"):

    input_data = pd.DataFrame([[pm25, pm10, no2, co]],
                              columns=['PM2.5','PM10','NO2','CO'])

    prediction = model.predict(input_data)[0]

    # AQI color logic
    if prediction > 200:
        aqi_color = "#ef4444"
        status_class = "bad"
        status_text = "Hazardous"
    elif prediction > 100:
        aqi_color = "#facc15"
        status_class = "moderate"
        status_text = "Moderate"
    else:
        aqi_color = "#22c55e"
        status_class = "good"
        status_text = "Good"

    # ------------------- CARDS -------------------
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div class="card">
        <h3>Current AQI</h3>
        <div class="metric" style="color:{aqi_color}">{round(prediction)}</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="card">
        <h3>Forecast</h3>
        +3h: {round(prediction+10)}<br>
        +6h: {round(prediction+20)}<br>
        +9h: {round(prediction+15)}
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="card">
        <h3>Status</h3>
        <p class="{status_class}">● {status_text}</p>
        </div>
        """, unsafe_allow_html=True)

    # ------------------- GRAPH -------------------
    st.subheader("📊 AQI Trend")

    chart_data = pd.DataFrame({
        "AQI": [
            prediction-20,
            prediction-10,
            prediction,
            prediction+10,
            prediction+20
        ]
    })

    st.line_chart(chart_data)

    # ------------------- ALERT -------------------
    st.subheader("🚨 Alerts")

    if prediction > 200:
        st.error("Hazardous Air Quality! Stay indoors.")
    elif prediction > 100:
        st.warning("Moderate Air Quality. Be cautious.")
    else:
        st.success("Air Quality is Good.")

    # ------------------- DECISION SUPPORT -------------------
    st.subheader("🧠 Decision Support System")

    if prediction > 200:
        st.markdown("""
        <div class="card">
        <b>Cause:</b> Traffic & Industrial Pollution<br><br>
        <b>Actions:</b><br>
        ✔ Avoid outdoor activities<br>
        ✔ Wear N95 mask<br>
        ✔ Restrict construction work
        </div>
        """, unsafe_allow_html=True)

    elif prediction > 100:
        st.markdown("""
        <div class="card">
        <b>Cause:</b> Moderate Pollution<br><br>
        <b>Actions:</b><br>
        ✔ Sensitive people stay indoors<br>
        ✔ Reduce outdoor exposure
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="card">
        <b>Status:</b> Safe Air<br><br>
        ✔ Outdoor activities allowed
        </div>
        """, unsafe_allow_html=True)

# ------------------- FOOTER -------------------
st.markdown("---")
st.caption("AI-Based AQI Prediction & Decision Support System")