import streamlit as st
import os
import json
from groq import Groq

# ==========================================
# 1. PAGE CONFIGURATION & BRANDING
# ==========================================
st.set_page_config(
    page_title="Dasher Earnings Coach | Supply Optimization Concept",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 Dasher Earnings Coach")
st.caption("DoorDash Logistics Optimization & Driver Retention AI Concept — Built by Chinmaiye Gandhi")
st.write("---")

# ==========================================
# 2. SAFE API CLIENT INITIALIZATION
# ==========================================
client = None
if "GROQ_API_KEY" in os.environ:
    client = Groq()
elif "GROQ_API_KEY" in st.secrets:
    client = Groq(api_key=st.secrets["GROQ_API_KEY"])
else:
    client = None

# ==========================================
# 3. INTERFACE LAYOUT (TWO-COLUMN SPLIT)
# ==========================================
col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("📊 Dasher Profile & Context")
    st.write("Simulate current driver metrics and live demand signals transmitted from the field.")
    
    # Contextual inputs to feed the optimization model
    zone = st.selectbox(
        "Current Market / Active Zone:",
        ["Metro Downtown & Business District", "University Campus & Student Housing", "Suburban Residential Hub", "Coastal/Beach Strip"]
    )
    
    vehicle = st.selectbox(
        "Vehicle Type:",
        ["Standard Sedan (Gasoline)", "Electric Vehicle (EV)", "E-Bike / Scooter", "Bicycle"]
    )
    
    experience = st.radio(
        "Dasher Lifecycle Tier:",
        ["New Dasher (First 30 Days - High Churn Risk)", "Mid-Tier (1-6 Months)", "Veteran Milestone Dasher"]
    )
    
    st.write("---")
    st.subheader("💬 Ask Your Earnings Coach")
    
    dasher_query = st.text_area(
        "Enter Dasher scenario or question:",
        value="Hey Coach! I have 4 hours to spare today. Gas is expensive right now. Should I log on right now for the midday lunch rush downtown, or should I save my battery and wait for the late-night college student rush? Where am I guaranteed the best orders?",
        height=140
    )

    optimize_button = st.button("⚡ Generate Strategic Shift Blueprint", type="primary")

# ==========================================
# 4. BACKEND PROCESSING & OPERATIONS ENGINE
# ==========================================
with col2:
    st.subheader("🤖 AI Coach Optimization Feed")
    
    # Handle missing API credentials cleanly
    if not client:
        st.error("🔑 **Groq API Key Not Found!** Please configure your `GROQ_API_KEY` to run calculations.")
        st.markdown(
            """
            ### Quick Cloud/Local Setup:
            * **If running locally:** Paste your free Groq key into `.streamlit/secrets.toml` as `GROQ_API_KEY = "your_key"`.
            * **If running on Streamlit Cloud:** Go to **App Settings -> Secrets** and paste your key there.
            """
        )
    
    elif optimize_button:
        if not dasher_query.strip():
            st.warning("Please type a question or scenario for the Coach to evaluate.")
        else:
            with st.spinner("Analyzing historical cluster data, supply liquidity ratios, and live order volume signals..."):
                try:
                    # System prompt configuring the coach behavior and business intelligence mandates
                    system_prompt = f"""You are the 'Dasher Earnings Coach'—an elite AI Logistics Operations & Retention Specialist at DoorDash.
Your mission is to maximize active drivers' earnings per hour, optimize their fuel/mileage efficiency, and lower operational frustration to reduce driver churn.

Analyze the driver's profile data and their question to provide highly tactical, encouraging, data-backed advice.
Driver Context:
- Active Market Zone: {zone}
- Vehicle Transport: {vehicle}
- Retention Risk Group: {experience}

You MUST return your final response as a valid, raw JSON object matching this exact structure. Do not wrap the output in markdown code blocks or backticks:
{{
  "coach_response_narrative": "A strategic, encouraging natural language advice paragraph addressing their query directly with tips on acceptance rates, stacking orders, or positioning.",
  "projected_hourly_earnings": "$24.50 - $31.00",
  "recommended_shift_window": "Optimal hours to log on today (e.g., 6:00 PM - 9:30 PM)",
  "high_yield_hotspots": ["Specific intersection or venue cluster 1", "Specific intersection or venue cluster 2"],
  "product_retention_impact": "How this specific coaching interaction mitigates driver churn or friction metrics for this tier."
}}"""

                    messages = [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": f"Optimize my schedule based on this query: {dasher_query}"}
                    ]
                    
                    # Call Groq endpoint using high-speed structured JSON layout
                    response = client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=messages,
                        response_format={"type": "json_object"},
                        temperature=0.3
                    )
                    
                    result_json = json.loads(response.choices[0].message.content)
                    
                    # --- RENDER DASHBOARD INSIGHTS ---
                    st.success("✨ Shift Optimization Strategy Ready!")
                    
                    # Executive Metrics Summary
                    m1, m2 = st.columns(2)
                    with m1:
                        st.metric(label="Projected Hourly Revenue", value=result_json.get("projected_hourly_earnings", "Calculating..."))
                    with m2:
                        st.metric(label="Target Operations Window", value=result_json.get("recommended_shift_window", "Dynamic"))
                    
                    # Tabbed layout for driver consumption vs product strategy review
                    tab1, tab2, tab3 = st.tabs(["💬 Personal Coaching Feed", "📍 Hotspot Blueprint", "📊 Product ROI Matrix"])
                    
                    with tab1:
                        st.write("### 📢 Real-Time Driver Guidance")
                        st.info(result_json.get("coach_response_narrative", "No narrative returned."))
                        
                    with tab2:
                        st.write("### 🧭 High-Yield Positioning Strategy")
                        st.write(f"Based on historical supply constraints in the **{zone}**, prioritize positioning your vehicle near these high-density dispatch clusters:")
                        for hotspot in result_json.get("high_yield_hotspots", []):
                            st.write(f"📍 **{hotspot}**")
                            
                    with tab3:
                        st.write("### 📈 Core Business Metric Impact")
                        st.success(f"**Operational Liquidity Defense:** {result_json.get('product_retention_impact', 'N/A')}")
                        st.markdown(
                            """
                            **How this concept drives marketplace efficiency:**
                            * **Combating Early Lifecycle Churn:** By giving new dashers immediate, algorithmic 'insider knowledge' on zone routing, we eliminate the early onboarding dry spells that cause drivers to abandon the platform.
                            * **Balancing Supply Pools:** Guiding drivers away from oversaturated zones and reallocating them to active fulfillment gaps optimizes overall order fulfillment velocity.
                            * **Lowering Overhead Costs:** Proactively resolving supply-routing uncertainty deflects repetitive 'Where should I drive?' support inquiries, directly driving down operational support ticket expenditures.
                            """
                        )
                        
                except Exception as e:
                    st.error(f"Failed to access the core optimization engine: {e}")
                    st.info("Ensure your API credentials are properly populated inside your environment file.")
                    
    else:
        st.info("👈 Set your current location, vehicle specs, and driver background on the left, then click 'Generate Strategic Shift Blueprint' to see the model run calculations.")