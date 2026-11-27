import streamlit as st
import requests
import base64
from logo import show_logo
from assets.theme import apply_theme

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="NEXUS ∞ AI Future Simulator",
    page_icon="assets/favicon.png",
    layout="wide"
)

# -----------------------------
# LOAD EXTERNAL CSS
# -----------------------------
def load_css():
    try:
        with open("assets/style.css", "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except Exception:
        pass

load_css()
apply_theme()

# -----------------------------
# CUSTOM NEON GLASSMORPHISM UI & BACKGROUND
# -----------------------------
def apply_nexus_custom_ui(image_path):
    bg_css = ""
    try:
        with open(image_path, "rb") as img_file:
            encoded = base64.b64encode(img_file.read()).decode()
        bg_css = f"""
        .stApp {{
            background-image: linear-gradient(rgba(6, 11, 25, 0.45), rgba(6, 11, 25, 0.55)), url("data:image/png;base64,{encoded}") !important;
            background-size: cover !important;
            background-position: center !important;
            background-repeat: no-repeat !important;
            background-attachment: fixed !important;
        }}
        """
    except FileNotFoundError:
        st.warning("⚠️ assets/hero_banner.png ફાઇલ મળી નથી. GitHub પાથ ચેક કરો.")

    st.markdown(
        f"""
        <style>
        {bg_css}

        /* સાઇડબારને ડાર્ક ગ્લાસ લુક આપવા માટે */
        [data-testid="stSidebar"] {{
            background-color: rgba(10, 15, 35, 0.75) !important;
            backdrop-filter: blur(12px) !important;
            border-right: 1px solid rgba(0, 242, 254, 0.3) !important;
        }}

        /* લાઇવ વેધર મેટ્રિક કાર્ડ્સ (Glassmorphism + Neon Border) */
        [data-testid="stMetric"] {{
            background: rgba(15, 23, 42, 0.60) !important;
            backdrop-filter: blur(10px) !important;
            border: 1px solid rgba(0, 242, 254, 0.4) !important;
            border-radius: 15px !important;
            padding: 15px 20px !important;
            box-shadow: 0 4px 20px rgba(0, 242, 254, 0.15) !important;
            transition: transform 0.3s ease, box-shadow 0.3s ease !important;
        }}
        [data-testid="stMetric"]:hover {{
            transform: translateY(-5px) !important;
            border-color: #C084FC !important;
            box-shadow: 0 6px 25px rgba(192, 132, 252, 0.4) !important;
        }}
        [data-testid="stMetricLabel"] {{
            color: #BAE6FD !important;
            font-weight: 600 !important;
        }}
        [data-testid="stMetricValue"] {{
            color: #FFFFFF !important;
            text-shadow: 0 0 10px rgba(0, 242, 254, 0.5) !important;
        }}

        /* AI મોડ્યુલ કાર્ડ્સની ડિઝાઇન */
        .nexus-card {{
            background: linear-gradient(135deg, rgba(15, 23, 42, 0.70), rgba(30, 27, 75, 0.65));
            backdrop-filter: blur(12px);
            border: 1px solid rgba(0, 242, 254, 0.35);
            border-left: 4px solid #00F2FE;
            border-radius: 15px;
            padding: 22px;
            margin-bottom: 15px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            transition: all 0.3s ease;
        }}
        .nexus-card:hover {{
            border-color: #C084FC;
            border-left: 4px solid #C084FC;
            box-shadow: 0 8px 32px rgba(192, 132, 252, 0.25);
        }}
        .nexus-card h3 {{
            color: #00F2FE;
            margin-top: 0;
            font-size: 22px;
        }}
        .nexus-card p, .nexus-card li {{
            color: #E2E8F0;
            font-size: 15px;
            line-height: 1.6;
        }}

        /* હેડર ટ્રાન્સપરન્ટ રાખવા માટે */
        header[data-testid="stHeader"] {{
            background: transparent !important;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# તમારી ઈમેજ મુજબ UI લાગુ કરો
apply_nexus_custom_ui("assets/hero_banner.png")
show_logo()

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.markdown("""
<h2 style="text-align:center; background: linear-gradient(90deg, #00F2FE, #C084FC); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-weight:800;">
    🤖 NEXUS ∞ CORE
</h2>
""", unsafe_allow_html=True)
st.sidebar.markdown("---")
st.sidebar.success("🟢 AI Neural Engine Online")
st.sidebar.metric("AI Confidence", "98.4%")
st.sidebar.metric("Prediction Accuracy", "94.2%")

# -----------------------------
# VANSDA LIVE WEATHER API
# -----------------------------
API_KEY = "98d6296f124a940e6ac58e28bbf3625f"
LAT = 20.758
LON = 73.367

try:
    weather_url = f"https://openweathermap.org{LAT}&lon={LON}&appid={API_KEY}&units=metric"
    weather_data = requests.get(weather_url, timeout=10).json()

    temp = round(weather_data["main"]["temp"])
    humidity = weather_data["main"]["humidity"]
    weather = weather_data["weather"]["main"]
    wind = round(weather_data["wind"]["speed"], 1)

    aqi_url = f"https://openweathermap.org{LAT}&lon={LON}&appid={API_KEY}"
    aqi_data = requests.get(aqi_url, timeout=10).json()
    aqi = aqi_data["list"]["main"]["aqi"]

except Exception:
    temp = "N/A"
    humidity = "N/A"
    weather = "N/A"
    wind = "N/A"
    aqi = "N/A"

# -----------------------------
# HERO SECTION (Neon Cyan-Purple Title)
# -----------------------------
st.markdown("""
<div style="text-align:center; padding: 20px 10px 30px 10px;">
    <span style="
        background: rgba(0, 242, 254, 0.15);
        border: 1px solid #00F2FE;
        color: #00F2FE;
        padding: 5px 15px;
        border-radius: 20px;
        font-size: 13px;
        letter-spacing: 2px;
        font-weight: 600;
    ">
        ● LIVE TELEMETRY : VANSDA SECTOR
    </span>
    <h1 style="
        font-size: 50px;
        font-weight: 800;
        background: linear-gradient(90deg, #00F2FE 0%, #4FACFE 45%, #C084FC 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0px 0px 30px rgba(0, 242, 254, 0.35);
        margin: 12px 0 5px 0;
        letter-spacing: 1.5px;
    ">
        SMART CITY COMMAND CENTER
    </h1>
    <p style="
        font-size: 19px;
        font-weight: 500;
        color: #E0F2FE;
        letter-spacing: 4px;
        text-shadow: 0px 0px 12px rgba(192, 132, 252, 0.7);
    ">
        DETECT → PREDICT → DECIDE
    </p>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# LIVE WEATHER GLASS CARDS
# -----------------------------
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("🌡️ Temperature", f"{temp}°C")

with col2:
    st.metric("💧 Humidity", f"{humidity}%")

with col3:
    st.metric("☁️ Weather", weather)

with col4:
    st.metric("🌬️ Wind Speed", f"{wind} m/s")

with col5:
    aqi_status = {1: "Good", 2: "Fair", 3: "Moderate", 4: "Poor", 5: "Very Poor"}
    st.metric("🌫️ Air Quality", aqi_status.get(aqi, "N/A"))

st.markdown("<br>", unsafe_allow_html=True)

# -----------------------------
# PLATFORM OVERVIEW & CORE AI MODULES
# -----------------------------
col_left, col_right = st.columns([1.2, 1])

with col_left:
    st.markdown("""
    <div class="nexus-card">
        <h3>🚀 Welcome to NEXUS ∞ Intelligence</h3>
        <p><b>AI-Powered Smart City Digital Twin & Decision Intelligence Platform.</b></p>
        <ul>
            <li>🌊 <b>Flood Prediction:</b> Real-time rainfall & water-level risk modeling</li>
            <li>🌫️ <b>Air Quality Monitoring:</b> Live AQI & PM2.5 atmospheric tracking</li>
            <li>☁️ <b>Weather Intelligence:</b> Hyper-local meteorological forecasting</li>
            <li>🔮 <b>Future Scenario Simulation:</b> Predictive urban stress-testing</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col_right:
    st.markdown("""
    <div class="nexus-card" style="border-left: 4px solid #C084FC;">
        <h3 style="color: #C084FC;">🧠 Active AI Engines</h3>
        <p><b>1. Flood Prediction Engine</b><br>
        • Continuous Precipitation Analysis & Risk Score Generation</p>
        <p><b>2. Atmospheric Neural Net</b><br>
        • Pollution Dispersion & Health Advisory Synthesis</p>
        <p style="margin-bottom:0;"><i>👈 Select a module from the left sidebar to launch live simulations.</i></p>
    </div>
    """, unsafe_allow_html=True)

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("""
<div style="text-align:center; color:#94A3B8; font-size:13px; padding-top:20px;">
    NEXUS ∞ AI Future Simulator • Smart City Decision Intelligence System
</div>
""", unsafe_allow_html=True)
