import streamlit as st
import pandas as pd
import requests

API_URL = "http://127.0.0.1:8000/api/v1"

st.set_page_config(page_title="Cloud Cost Optimizer", layout="wide")

st.title("☁️ Cloud Cost Optimizer & Remediation Engine")

# --- SIDEBAR ---
st.sidebar.header("Actions")

if st.sidebar.button("1. Ingest Mock Data"):
    with st.spinner("Ingesting data into database..."):
        try:
            res = requests.post(f"{API_URL}/ingest")
            if res.status_code == 200:
                st.sidebar.success(res.json()["message"])
            else:
                st.sidebar.error(res.text)
        except Exception as e:
            st.sidebar.error(f"Failed to connect to API: {e}")

if st.sidebar.button("2. Run Optimizer Engine"):
    with st.spinner("Scanning for waste (> 90 days idle)..."):
        try:
            res = requests.post(f"{API_URL}/optimize")
            if res.status_code == 200:
                st.sidebar.success(res.json()["message"])
            else:
                st.sidebar.error(res.text)
        except Exception as e:
            st.sidebar.error(f"Failed to connect to API: {e}")

st.sidebar.markdown("---")
st.sidebar.header("Security")
user_api_key = st.sidebar.text_input("Enter API Key to enable Remediation", type="password")

# --- MAIN DASHBOARD ---
tab1, tab2 = st.tabs(["📊 Resource Overview", "🛠️ Recommendations & Remediation"])

with tab1:
    st.subheader("Current Cloud Resources")
    try:
        res = requests.get(f"{API_URL}/resources?limit=200")
        if res.status_code == 200:
            data = res.json()
            if data:
                df = pd.DataFrame(data)
                
                # Metrics
                col1, col2, col3 = st.columns(3)
                total_cost = df["cost_per_month"].sum()
                col1.metric("Total Monthly Cost", f"${total_cost:,.2f}")
                col2.metric("Total Resources", len(df))
                
                waste_df = df[(df["status"].isin(["stopped", "unattached"])) & (df["idle_days"] > 90)]
                waste_cost = waste_df["cost_per_month"].sum()
                col3.metric("Estimated Waste (>90d)", f"${waste_cost:,.2f}", delta="-Potential Savings", delta_color="inverse")
                
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No resources found. Please click 'Ingest Mock Data' on the sidebar.")
    except Exception as e:
        st.error(f"API Error: Is the FastAPI server running? {e}")

with tab2:
    st.subheader("Waste Recommendations (> 90 Days Idle)")
    try:
        res = requests.get(f"{API_URL}/recommendations")
        if res.status_code == 200:
            recs = res.json()
            if recs:
                for rec in recs:
                    with st.expander(f"🔴 {rec['rule_name']} - {rec['resource_id']} (Savings: ${rec['savings_per_month']:.2f}/mo)"):
                        st.markdown(f"**Remediation Command Generated:**")
                        st.code(rec['remediation_cli'], language="bash")
                        
                        if st.button(f"Execute Remediation", key=f"btn_{rec['id']}"):
                            if not user_api_key:
                                st.error("Please enter your API Key in the sidebar.")
                            else:
                                with st.spinner("Applying..."):
                                    headers = {"X-API-Key": user_api_key}
                                    apply_res = requests.post(f"{API_URL}/remediate/{rec['id']}", headers=headers)
                                    if apply_res.status_code == 200:
                                        st.success(apply_res.json()["message"])
                                        st.info(f"Executed: `{apply_res.json()['command_executed']}`")
                                        st.rerun()
                                    elif apply_res.status_code == 403:
                                        st.error("Forbidden: Invalid API Key")
                                    else:
                                        st.error(apply_res.text)
            else:
                st.success("No pending recommendations! Your infrastructure is fully optimized.")
    except Exception as e:
        st.error(f"API Error: {e}")
