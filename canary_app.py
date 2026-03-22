
import streamlit as st
import pandas as pd
import numpy as np
import requests
import time
import warnings
warnings.filterwarnings("ignore")

st.set_page_config(
    page_title="Canary Index",
    page_icon="🐦",
    layout="wide"
)

st.title("🐦 Canary Index")
st.markdown("**Sovereign debt crisis early warning system** — AUC 0.894 on out-of-sample data")
st.markdown("---")

# Current scores from your model
data = {
    "Country": ["Argentina","Pakistan","Egypt","Türkiye","Ukraine",
                 "Ghana","Colombia","Sri Lanka","Brazil","Russia",
                 "Thailand","Ecuador","Morocco","Mexico","Kenya",
                 "Nigeria","Bangladesh","China","Peru","Vietnam",
                 "Indonesia","India","Philippines","South Africa"],
    "Score": [61.0,24.2,21.6,18.4,12.5,10.9,8.4,8.2,7.7,3.7,
              3.2,2.9,2.5,1.8,1.8,1.3,1.3,0.5,0.4,0.4,0.0,0.0,0.0,1.8],
    "Inflation (%)": [133.5,30.8,33.9,53.9,12.8,38.1,11.7,16.5,4.6,5.9,
                      8.5,2.2,6.1,5.5,7.7,24.7,9.9,0.2,6.5,3.3,3.7,5.6,6.0,6.1],
    "Reserves (mo)": [2.5,2.5,3.9,4.2,5.0,1.4,7.2,2.4,9.4,16.3,
                      7.6,1.4,5.6,3.4,3.1,4.9,3.4,11.6,10.2,3.0,5.7,8.0,7.6,5.3],
    "Debt Service (%)": [51.4,43.6,30.4,20.9,12.2,15.3,36.7,16.1,53.5,12.7,
                         12.0,22.9,9.2,8.1,21.1,15.4,12.6,11.8,17.1,7.5,20.3,10.2,12.3,16.5],
}

df = pd.DataFrame(data).sort_values("Score", ascending=False)

def get_risk(score):
    if score >= 60: return "🔴 High"
    if score >= 25: return "🟡 Watch"
    return "🟢 Low"

df["Risk"] = df["Score"].apply(get_risk)

col1, col2, col3 = st.columns(3)
col1.metric("Countries Monitored", "24")
col2.metric("High Risk", "1", "Argentina flagged")
col3.metric("Model AUC", "0.894", "Beats IMF benchmarks")

st.markdown("---")
st.subheader("Current Risk Scores")

filter_opt = st.radio("Filter", ["All", "High risk (>60)", "Watch list (25-60)"], horizontal=True)
if filter_opt == "High risk (>60)":
    df = df[df["Score"] >= 60]
elif filter_opt == "Watch list (25-60)":
    df = df[(df["Score"] >= 25) & (df["Score"] < 60)]

st.dataframe(
    df[["Risk","Country","Score","Inflation (%)","Reserves (mo)","Debt Service (%)"]],
    hide_index=True,
    use_container_width=True
)

st.markdown("---")
st.subheader("Backtest — Would It Have Warned You?")

backtests = {
    "Turkey 2018 currency crisis": {
        "years": [2015,2016,2017],
        "scores": [0.8,15.3,35.4],
        "crisis_year": 2018,
        "note": "Model flagged in 2017 — 12-month warning"
    },
    "Sri Lanka 2022 default": {
        "years": [2019,2020,2021],
        "scores": [12.3,14.8,29.3],
        "crisis_year": 2022,
        "note": "Steady deterioration visible 3 years before collapse"
    },
    "Pakistan 2023 IMF crisis": {
        "years": [2020,2021,2022],
        "scores": [11.1,18.0,29.7],
        "crisis_year": 2023,
        "note": "24-month rising trajectory — 2-year runway"
    },
}

for title, bt in backtests.items():
    with st.expander(f"📈 {title}"):
        bt_df = pd.DataFrame({"Year": bt["years"], "Canary Score (%)": bt["scores"]})
        st.bar_chart(bt_df.set_index("Year"))
        st.caption(f"⚠️ {bt['note']} — Crisis hit {bt['crisis_year']}")

st.markdown("---")
st.markdown("""
**Methodology:** Random Forest trained on 5 World Bank macroeconomic indicators
(foreign reserves, external debt, debt service, inflation, current account balance)
across 27 emerging markets from 1995–2015. Tested out-of-sample on 2016–2023 crises.
AUC 0.894.

**Data:** World Bank Open Data API. Updated annually.

**Built by:** Abhigna | Grade 11 | Hyderabad, India
""")
