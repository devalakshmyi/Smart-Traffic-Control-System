import streamlit as st
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Smart Traffic Control System",
    page_icon="🚦",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
}

[data-testid="metric-container"] {
    background-color: #1E293B;
    border: 1px solid #334155;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.3);
}

.stButton > button {
    width: 100%;
    height: 3em;
    border-radius: 12px;
    font-size: 18px;
    font-weight: bold;
}

.sidebar .sidebar-content {
    background-color: #111827;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div style="
background: linear-gradient(90deg,#06B6D4,#3B82F6);
padding:25px;
border-radius:20px;
text-align:center;
margin-bottom:20px;
">

<h1 style="color:white;">
🚦 Smart Traffic Control Dashboard
</h1>

<h4 style="color:white;">
Fuzzy Logic Based Intelligent Signal Management
</h4>

</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# DESCRIPTION
# --------------------------------------------------

st.markdown("""
### 📌 Project Overview

This Smart Traffic Control System uses **Fuzzy Logic** to dynamically
calculate green signal duration based on:

- Traffic Density
- Vehicle Waiting Time

The objective is to reduce congestion and optimize traffic flow.
""")

# --------------------------------------------------
# SIDEBAR INPUTS
# --------------------------------------------------

st.sidebar.title("⚙ Control Panel")

traffic_input = st.sidebar.slider(
    "Traffic Density (Vehicles)",
    0,
    100,
    50
)

wait_input = st.sidebar.slider(
    "Waiting Time (Seconds)",
    0,
    120,
    60
)

# --------------------------------------------------
# DASHBOARD METRICS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "🚗 Traffic Density",
        f"{traffic_input}"
    )

with col2:
    st.metric(
        "⏳ Waiting Time",
        f"{wait_input}s"
    )

with col3:
    st.metric(
        "🛣 System Status",
        "ACTIVE"
    )

# --------------------------------------------------
# FUZZY VARIABLES
# --------------------------------------------------

traffic = ctrl.Antecedent(
    np.arange(0, 101, 1),
    'traffic'
)

wait = ctrl.Antecedent(
    np.arange(0, 121, 1),
    'wait'
)

green = ctrl.Consequent(
    np.arange(10, 91, 1),
    'green'
)

# --------------------------------------------------
# MEMBERSHIP FUNCTIONS
# --------------------------------------------------

traffic['low'] = fuzz.trimf(
    traffic.universe,
    [0, 0, 40]
)

traffic['medium'] = fuzz.trimf(
    traffic.universe,
    [20, 50, 80]
)

traffic['high'] = fuzz.trimf(
    traffic.universe,
    [60, 100, 100]
)

wait['short'] = fuzz.trimf(
    wait.universe,
    [0, 0, 40]
)

wait['medium'] = fuzz.trimf(
    wait.universe,
    [20, 60, 100]
)

wait['long'] = fuzz.trimf(
    wait.universe,
    [80, 120, 120]
)

green['short'] = fuzz.trimf(
    green.universe,
    [10, 20, 40]
)

green['medium'] = fuzz.trimf(
    green.universe,
    [30, 50, 70]
)

green['long'] = fuzz.trimf(
    green.universe,
    [60, 90, 90]
)

# --------------------------------------------------
# RULES
# --------------------------------------------------

rule1 = ctrl.Rule(
    traffic['low'] & wait['short'],
    green['short']
)

rule2 = ctrl.Rule(
    traffic['low'] & wait['medium'],
    green['short']
)

rule3 = ctrl.Rule(
    traffic['low'] & wait['long'],
    green['medium']
)

rule4 = ctrl.Rule(
    traffic['medium'] & wait['short'],
    green['medium']
)

rule5 = ctrl.Rule(
    traffic['medium'] & wait['medium'],
    green['medium']
)

rule6 = ctrl.Rule(
    traffic['medium'] & wait['long'],
    green['long']
)

rule7 = ctrl.Rule(
    traffic['high'] & wait['short'],
    green['long']
)

rule8 = ctrl.Rule(
    traffic['high'] & wait['medium'],
    green['long']
)

rule9 = ctrl.Rule(
    traffic['high'] & wait['long'],
    green['long']
)

system = ctrl.ControlSystem([
    rule1,
    rule2,
    rule3,
    rule4,
    rule5,
    rule6,
    rule7,
    rule8,
    rule9
])

# --------------------------------------------------
# CALCULATE BUTTON
# --------------------------------------------------

if st.button("🚀 Calculate Signal Timing"):

    simulation = ctrl.ControlSystemSimulation(system)

    simulation.input['traffic'] = traffic_input
    simulation.input['wait'] = wait_input

    simulation.compute()

    green_time = simulation.output['green']

    st.markdown("---")

    st.metric(
        "🚦 Recommended Green Signal Duration",
        f"{green_time:.2f} sec"
    )

    # Traffic Status

    if traffic_input < 30:

        st.success(
            "🟢 Traffic Status: LOW"
        )

    elif traffic_input < 70:

        st.warning(
            "🟡 Traffic Status: MEDIUM"
        )

    else:

        st.error(
            "🔴 Traffic Status: HIGH"
        )

    # Signal Recommendation

    if green_time < 40:

        st.markdown(
            "## 🔴 Short Green Signal Required"
        )

    elif green_time < 60:

        st.markdown(
            "## 🟡 Moderate Green Signal Required"
        )

    else:

        st.markdown(
            "## 🟢 Extended Green Signal Required"
        )

    # Summary

    st.markdown("### 📊 Analysis Summary")

    c1, c2 = st.columns(2)

    with c1:
        st.info(
            f"Traffic Density: {traffic_input} vehicles"
        )

    with c2:
        st.info(
            f"Waiting Time: {wait_input} seconds"
        )

# --------------------------------------------------
# INFORMATION PANEL
# --------------------------------------------------

with st.expander("ℹ How This System Works"):

    st.write("""
    The system uses Fuzzy Logic to simulate human-like
    decision making for traffic control.

    Inputs:
    • Traffic Density
    • Waiting Time

    Output:
    • Recommended Green Signal Duration

    Benefits:
    • Reduced Congestion
    • Better Traffic Flow
    • Dynamic Signal Control
    """)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "🚦  Soft Computing Project | Computer Science"
)