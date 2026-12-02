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

# Sidebar: Exact Appliance Inputs (100% Grid Electricity Baseline)
st.sidebar.header("🔌 Daily Idle Appliance Audit")
st.sidebar.caption("Baseline assumes 100% conventional grid electricity (No rooftop solar installed):")

fans = st.sidebar.slider("Idle Ceiling Fans (75W each)", 0, 100, 24)
lights = st.sidebar.slider("Idle LED Tube Lights (20W each)", 0, 100, 19)
pcs = st.sidebar.slider("Idle Computer Lab PCs (200W each)", 0, 50, 7)
acs = st.sidebar.slider("Idle Split ACs (1500W each)", 0, 10, 1)
idle_hours = st.sidebar.slider("Daily Idle Duration (Hours)", 0.25, 5.0, 1.50, 0.25)

st.sidebar.divider()
st.sidebar.header("🌿 Passive Green & Conservation Offset")
daylight_pct = st.sidebar.slider("Daylight Harvesting & Cross-Ventilation Offset (%)", 0, 50, 0, 5)
wings = st.sidebar.selectbox("Scale Across Campus Wings/Blocks", [1, 2, 3, 4], index=0)

# Physics & Cost Calculations (100% Grid Power)
total_watts = (fans * 75) + (lights * 20) + (pcs * 200) + (acs * 1500)
daily_gross_kwh = (total_watts * idle_hours) / 1000.0
monthly_gross_kwh = daily_gross_kwh * 22 * wings  # 22 school working days/month

# Net Wasted Grid Electricity after Passive Green Practices (Daylighting / Natural Cooling)
net_grid_waste_kwh = monthly_gross_kwh * (1 - (daylight_pct / 100.0))

# Financial, Carbon & Tree Equivalents (Telangana/India Institutional Benchmarks)
monthly_cost_inr = net_grid_waste_kwh * 8.0          # ₹8.00 per kWh tariff
monthly_co2_kg = net_grid_waste_kwh * 0.82           # 0.82 kg CO2 per kWh (CEA India)
yearly_trees_needed = (monthly_co2_kg * 12) / 21.0     # 1 mature tree absorbs ~21 kg CO2/yr

# KPI Metrics Row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Monthly Grid Waste", f"{net_grid_waste_kwh:,.2f} kWh")
col2.metric("Monthly Financial Loss", f"₹ {monthly_cost_inr:,.2f}")
col3.metric("Avoidable CO₂ Emissions", f"{monthly_co2_kg:,.2f} kg")
col4.metric("Trees Needed to Offset/Yr", f"{yearly_trees_needed:,.1f} 🌳")

st.divider()

# Smart Decision Engine: High Waste vs. Low Consumption Mode
st.subheader("🧠 Automated Poka-Yoke Diagnosis & Action Plan")

if net_grid_waste_kwh > 120:
    st.error(f"🚨 **HIGH WASTAGE ALERT ({net_grid_waste_kwh:,.2f} kWh/month):** Immediate Countermeasures Required!")
    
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
        st.markdown(f"""
        * **Daylight Harvesting:** Open classroom blinds and windows between **9:00 AM – 2:30 PM** to eliminate daytime tube-light dependency.
        * **Natural Cross-Ventilation:** Use corridor windows during cooler morning/winter hours to cut fan runtime by 30%.
        * **Standalone Solar Sensor Bulbs:** Replace wired washroom/corridor lights with low-cost plug-and-play solar motion bulbs (no rooftop grid needed!).
        """)

elif net_grid_waste_kwh > 45:
    st.warning(f"⚠️ **MODERATE WASTAGE ZONE ({net_grid_waste_kwh:,.2f} kWh/month):** Good progress, room to optimize.")
    st.markdown("""
    **Targeted Optimization Tips:**
    1. **Lock In Break-Time Shutoffs:** Ensure fans and lights are switched off during PT, library, and lab periods.
    2. **Maximize Daylight Harvesting:** Increase natural lighting usage to push wasted units below **45 kWh/month**.
    3. **Weekly Audit:** Log Friday consumption numbers here to enter the **Green Optimal Zone**.
    """)

else:
    st.success(f"🌟 **OPTIMAL ECO-ZONE: GRADE A ({net_grid_waste_kwh:,.2f} kWh/month):** Standardization & Scaling Mode Active!")
    
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### 🔒 QC Step 11: Standardize & Sustain")
        st.markdown("""
        * **Benchmark Locked:** Today's low-waste profile is set as the **Standard Operating Procedure (SOP)** for this wing.
        * **Zero-Slippage Routine:** Continue daily end-of-day switchboard verification to prevent energy creep.
        * **Eco-Champion Badge:** This wing is saving the equivalent of **~10+ trees' worth of carbon** annually!
        """)
    with c2:
        st.markdown("### 📢 QC Step 12: Echo Your Eco Vision (Future Plan)")
        st.markdown("""
        * **Horizontal Deployment:** Replicate this zero-cost checklist across all remaining campus blocks.
        * **Proposed Green Upgrade:** Use the **₹ saved from cutting grid waste** to fund phased rooftop solar panels or solar corridor lights next academic year!
        * **Community Ripple:** Encourage students to run this same audit at home.
        """)

st.divider()

# QCFI Before vs After Comparison Chart
st.subheader("📊 QCFI Case Study Validation: Before vs. After Countermeasures")

baseline_monthly = 117.74 * wings  # 5-Day Average Monthly Baseline (117.74 kWh/wing)
chart_df = pd.DataFrame({
    "Phase": ["1. Baseline Audit (100% Grid)", "2. After EcoEcho Countermeasures"],
    "Monthly Wasted Grid Electricity (kWh)": [baseline_monthly, net_grid_waste_kwh]
}).set_index("Phase")

st.bar_chart(chart_df, color="#2E7D32")
st.caption("Baseline reference: 5-Day Wing Audit Average (5.35 kWh/day × 22 school days = 117.74 kWh/month per wing).")
