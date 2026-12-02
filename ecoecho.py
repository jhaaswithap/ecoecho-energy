import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="EcoEcho | QCFI Grid Electricity & Waste Optimizer",
    page_icon="🌱",
    layout="wide"
)

# Header
st.title("🌱 EcoEcho: Campus Grid Electricity & Waste Optimizer")
st.markdown("**QCFI Conclave Case Study Countermeasure** | Theme: *Echo Your Eco Vision*")
st.caption("Topic: Reduction of Unmonitored Grid Electricity Wastage and Carbon Footprint in School Campus")

st.divider()

# Sidebar: Current Campus Wastage Audit Inputs
st.sidebar.header("🔌 Step 1: Enter Current Idle Wastage")
st.sidebar.caption("Slide UP to simulate higher wastage, or DOWN to simulate conservation:")

fans = st.sidebar.slider("Idle Ceiling Fans Left ON (75W each)", 0, 100, 20)
lights = st.sidebar.slider("Idle LED Tube Lights Left ON (20W each)", 0, 100, 15)
pcs = st.sidebar.slider("Idle Computer Lab PCs Left ON (200W each)", 0, 50, 5)
acs = st.sidebar.slider("Idle Split ACs Left ON (1500W each)", 0, 10, 1)
idle_hours = st.sidebar.slider("Daily Idle Duration (Hours)", 0.25, 5.0, 1.25, 0.25)

st.sidebar.divider()
st.sidebar.header("🌿 Step 2: Apply EcoEcho Countermeasures")
efficiency_gain = st.sidebar.slider("EcoEcho Protocol Adoption & Daylight Offset (%)", 10, 90, 70, 5)
wings = st.sidebar.selectbox("Scale Across Campus Wings/Blocks", [1, 2, 3, 4], index=0)

# Physics & Cost Calculations
total_watts = (fans * 75) + (lights * 20) + (pcs * 200) + (acs * 1500)
daily_before_kwh = (total_watts * idle_hours) / 1000.0
monthly_before_kwh = daily_before_kwh * 22 * wings  # Current unmonitored wastage

# After applying EcoEcho Countermeasures
monthly_after_kwh = monthly_before_kwh * (1 - (efficiency_gain / 100.0))
kwh_saved = monthly_before_kwh - monthly_after_kwh

# Financial, Carbon & Tree Equivalents (Telangana/India Institutional Benchmarks)
money_saved_inr = kwh_saved * 8.0                 # ₹8.00 per kWh tariff
co2_saved_kg = kwh_saved * 0.82                   # 0.82 kg CO2 per kWh (CEA India)
yearly_trees_saved = ((co2_saved_kg * 12) / 21.0) # 1 mature tree absorbs ~21 kg CO2/yr

# KPI Metrics Row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Before (Unmonitored Waste)", f"{monthly_before_kwh:,.2f} kWh/mo")
col2.metric("After EcoEcho Protocol", f"{monthly_after_kwh:,.2f} kWh/mo", f"-{efficiency_gain}% Waste")
col3.metric("Monthly Money Saved", f"₹ {money_saved_inr:,.2f}")
col4.metric("Equivalent Trees Saved/Yr", f"{yearly_trees_saved:,.1f} 🌳")

st.divider()

# Smart Decision Engine: High Waste vs. Low Consumption Mode
st.subheader("🧠 Automated Poka-Yoke Diagnosis & Action Plan")

if monthly_before_kwh > 100:
    st.error(f"🚨 **HIGH WASTAGE DETECTED ({monthly_before_kwh:,.2f} kWh/month):** Immediate Countermeasures Required!")
    
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### ⚡ Step 1: Zero-Cost Poka-Yoke Fixes")
        st.markdown("""
        * **Pareto Priority (Lab AC & PCs):** Heavy lab equipment drives over 65% of waste. Enforce a **10-minute PC Auto-Sleep** and shut off Lab ACs 15 minutes before breaks.
        * **Student Eco-Monitor Checklist:** Assign 2 class monitors per room to verify all switches are OFF before lunch, assembly, and dispersal.
        * **Switchboard Color-Coding:** Label high-load switches (ACs/Projectors) in **Red** so staff spot idle loads immediately.
        """)
    with c2:
        st.markdown("### 🌿 Step 2: Passive & Low-Cost Green Solutions")
        st.markdown("""
        * **Daylight Harvesting:** Open classroom blinds and windows between **9:00 AM – 2:30 PM** to eliminate daytime tube-light dependency.
        * **Natural Cross-Ventilation:** Use corridor windows during cooler morning/winter hours to cut fan runtime by 30%.
        * **Standalone Solar Sensor Bulbs:** Replace wired washroom/corridor bulbs with low-cost plug-and-play solar motion bulbs.
        """)

elif monthly_before_kwh > 45:
    st.warning(f"⚠️ **MODERATE WASTAGE ZONE ({monthly_before_kwh:,.2f} kWh/month):** Good progress, room to optimize.")
    st.markdown("""
    **Targeted Optimization Tips:**
    1. **Lock In Break-Time Shutoffs:** Ensure fans and lights are switched off during PT, library, and lab periods.
    2. **Maximize Daylight Harvesting:** Increase natural lighting usage to push wasted units below **45 kWh/month**.
    3. **Weekly Audit:** Log Friday consumption numbers here to enter the **Green Optimal Zone**.
    """)

else:
    st.success(f"🌟 **OPTIMAL ECO-ZONE: GRADE A ({monthly_before_kwh:,.2f} kWh/month):** Standardization & Scaling Mode Active!")
    
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### 🔒 QC Step 11: Standardize & Sustain")
        st.markdown("""
        * **Benchmark Locked:** Today's low-waste profile is set as the **Standard Operating Procedure (SOP)** for this wing.
        * **Zero-Slippage Routine:** Continue daily end-of-day switchboard verification to prevent energy creep.
        * **Eco-Champion Badge:** Your wing is maintaining peak energy discipline!
        """)
    with c2:
        st.markdown("### 📢 QC Step 12: Echo Your Eco Vision (Future Plan)")
        st.markdown("""
        * **Horizontal Deployment:** Replicate this zero-cost checklist across all remaining campus blocks.
        * **Proposed Green Upgrade:** Reinvest the **₹ saved from cutting grid waste** to fund phased rooftop solar panels next academic year!
        * **Community Ripple:** Encourage students to run this same audit at home.
        """)

st.divider()

# QCFI Before vs After Comparison Chart (Always shows Before vs After clearly!)
st.subheader("📊 QCFI Case Study Validation: Before vs. After Countermeasures")

chart_df = pd.DataFrame({
    "Phase": ["1. Before (Unmonitored Wastage)", "2. After EcoEcho Protocol"],
    "Monthly Wasted Grid Electricity (kWh)": [monthly_before_kwh, monthly_after_kwh]
}).set_index("Phase")

st.bar_chart(chart_df, color="#2E7D32")
st.caption("Live comparison showing unmonitored grid electricity wastage vs. projected wastage after applying EcoEcho Poka-Yoke & Daylight Harvesting countermeasures.")
