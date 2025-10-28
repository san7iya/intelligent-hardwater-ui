import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ------------------------------
# PAGE CONFIGURATION
# ------------------------------
st.set_page_config(
    page_title="IHWMS Dashboard",
    layout="wide",
    page_icon="💧",
)

# ------------------------------
# SIDEBAR NAVIGATION
# ------------------------------
st.sidebar.title("💧 IHWMS Menu")
page = st.sidebar.radio("Navigate to:", ["Dashboard", "Prediction", "Recommendations", "About"])

# Generate mock data
dates = pd.date_range(end=pd.Timestamp.today(), periods=30)
hardness = 120 + 10 * np.sin(np.arange(30) / 3.5) + np.random.normal(0, 3, 30)
df = pd.DataFrame({"Date": dates, "Hardness": hardness})

# ------------------------------
# DASHBOARD SECTION
# ------------------------------
if page == "Dashboard":
    st.title("📊 Intelligent Hard Water Management System")
    st.markdown("### Real-time Water Hardness Overview")

    fig = px.line(
        df,
        x="Date",
        y="Hardness",
        title="Water Hardness Levels Over Time",
        markers=True,
        color_discrete_sequence=["#0077b6"]
    )
    st.plotly_chart(fig, use_container_width=True)

    avg_hardness = np.mean(hardness)
    max_hardness = np.max(hardness)
    min_hardness = np.min(hardness)

    col1, col2, col3 = st.columns(3)
    col1.metric("Average Hardness", f"{avg_hardness:.2f} ppm")
    col2.metric("Max Hardness", f"{max_hardness:.2f} ppm")
    col3.metric("Min Hardness", f"{min_hardness:.2f} ppm")

# ------------------------------
# PREDICTION SECTION
# ------------------------------
elif page == "Prediction":
    st.title("🔮 Predict Future Hardness Levels")

    st.write("Enter or simulate new sensor data to estimate upcoming hardness levels:")

    new_value = st.slider("Simulate new reading (ppm):", 80, 200, 130)
    prediction = new_value + np.random.normal(0, 2)

    st.success(f"Predicted future hardness level: **{prediction:.2f} ppm**")

    if prediction > 150:
        st.error("⚠️ Warning: Hard water detected — consider softening treatment.")
    elif prediction < 100:
        st.warning("💧 Soft water levels — monitor for corrosion risk.")
    else:
        st.info("✅ Water hardness within normal range.")

# ------------------------------
# RECOMMENDATION SECTION
# ------------------------------
elif page == "Recommendations":
    st.title("🧠 System Recommendations")

    st.markdown("""
    ### Based on Current Trends:
    - 💧 Maintain regular filter cleaning schedule.
    - 🔄 Calibrate sensors every 2 weeks.
    - 📈 Monitor hardness levels above 150 ppm closely.
    - 🧪 Schedule chemical testing monthly.
    """)

    st.markdown("---")
    st.markdown("### Automated Insights (Mock Data)")
    st.info("Water hardness levels stable. No immediate action required.")

# ------------------------------
# ABOUT SECTION
# ------------------------------
elif page == "About":
    st.title("ℹ️ About the Project")
    st.markdown("""
    **Intelligent Hard Water Management System (IHWMS)**  
    is designed to monitor, predict, and manage water hardness using data-driven insights.

    **Features:**
    - Real-time hardness monitoring  
    - Predictive analytics  
    - Automated recommendations  
    - Modular model integration (Rule-based, Random Forest, ARIMA, NLP, LSTM)

    **Status:** UI prototype — backend integration in progress.
    """)

# ------------------------------
# FOOTER
# ------------------------------
st.markdown("---")
st.caption("© 2025 IHWMS | Prototype UI built with Streamlit 💧")
