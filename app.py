import os
import streamlit as st
import pandas as pd
import plotly.express as px
from stravalib.client import Client
from dotenv import load_dotenv

# 1. SETUP & CONFIG ENVIRONMENT
load_dotenv(override=True)

st.set_page_config(page_title="Berkay's Strava Dashboard", page_icon="🏃", layout="wide")

CLIENT_ID = os.getenv('STRAVA_CLIENT_ID')
CLIENT_SECRET = os.getenv('STRAVA_CLIENT_SECRET')
REFRESH_TOKEN = os.getenv('STRAVA_REFRESH_TOKEN')

client = Client()
client.token_expires = 0 

authenticated = False
if CLIENT_ID and CLIENT_SECRET and REFRESH_TOKEN:
    try:
        token_response = client.refresh_access_token(
            client_id=CLIENT_ID,
            client_secret=CLIENT_SECRET,
            refresh_token=REFRESH_TOKEN
        )
        client.access_token = token_response['access_token']
        client.refresh_token = token_response['refresh_token']
        authenticated = True
    except Exception as e:
        st.error(f"🔒 Background Authentication Failure: {e}")
else:
    st.error("⚠️ Missing credentials in your .env file.")

# 2. DATA RETRIEVAL (Cached for 1 hour)
@st.cache_data(ttl=3600)
def get_strava_data():
    columns = ["Date", "Name", "Type", "Distance (km)", "Time (min)"]
    try:
        activities = client.get_activities(limit=100)
        data = []
        for a in activities:
            duration_seconds = 0
            if a.moving_time:
                if hasattr(a.moving_time, 'total_seconds'):
                    duration_seconds = a.moving_time.total_seconds()
                elif hasattr(a.moving_time, 'seconds'):
                    duration_seconds = a.moving_time.seconds
                else:
                    duration_seconds = float(a.moving_time)

            raw_type = str(a.type)
            clean_type = raw_type.split('.')[-1].replace("'", "").replace("Workspace", "").replace(">", "").strip()

            data.append({
                "Date": pd.to_datetime(a.start_date_local).tz_localize(None),
                "Name": str(a.name),
                "Type": clean_type, 
                "Distance (km)": float(a.distance) / 1000 if a.distance else 0.0,
                "Time (min)": float(duration_seconds) / 60
            })
        return pd.DataFrame(data)
    except Exception as e:
        st.error(f"Error communicating with Strava API: {e}")
        return pd.DataFrame(columns=columns)

# 3. RENDER CONTENT
st.title("🏃 Berkay's Running Dashboard")

if authenticated:
    df = get_strava_data()

    if not df.empty:
        run_df = df[df['Type'].str.contains('Run', case=False, na=False)].copy()
        
        if not run_df.empty:
            # Environment Logic
            run_df['Environment'] = run_df['Name'].apply(
                lambda x: 'Treadmill' if 'treadmill' in x.lower() else 'Outdoor'
            )
            
            # Core Totals
            total_dist = run_df['Distance (km)'].sum()
            total_runs = len(run_df)
            
            run_df['Pace_Decimal'] = run_df['Time (min)'] / run_df['Distance (km)']
            avg_pace_val = run_df['Time (min)'].sum() / total_dist if total_dist > 0 else 0
            
            run_df['Pace (min/km)'] = run_df['Pace_Decimal'].apply(
                lambda x: f"{int(x)}:{int((x % 1) * 60):02d}" if x > 0 and not pd.isna(x) else "0:00"
            )
            avg_pace_str = f"{int(avg_pace_val)}:{int((avg_pace_val % 1) * 60):02d}" if avg_pace_val > 0 else "0:00"

            # Personal Records (PR) Calculation
            pr_run = run_df.loc[run_df['Distance (km)'].idxmax()]
            pr_dist = pr_run['Distance (km)']
            pr_dist_name = pr_run['Name']
            
            valid_runs = run_df[run_df['Distance (km)'] > 1.0]
            if not valid_runs.empty:
                fastest_run = valid_runs.loc[valid_runs['Pace_Decimal'].idxmin()]
                pr_pace_val = fastest_run['Pace_Decimal']
                pr_pace_str = f"{int(pr_pace_val)}:{int((pr_pace_val % 1) * 60):02d}"
                pr_pace_name = fastest_run['Name']
            else:
                pr_pace_str = "0:00"
                pr_pace_name = "N/A"

            # DISPLAY: Main Running Metrics
            st.subheader("📊 Season Overview")
            col1, col2, col3 = st.columns(3)
            col1.metric("Total Distance", f"{total_dist:.1f} km")
            col2.metric("Total Runs", total_runs)
            col3.metric("Average Pace", f"{avg_pace_str} min/km")

            # DISPLAY: Personal Records Custom Inline Widget
            st.markdown("### 🏆 Personal Records (PRs)")
            pr_col1, pr_col2 = st.columns(2)
            
            with pr_col1:
                st.markdown(f"""
                <div style="padding: 12px; border-radius: 6px; background-color: rgba(250, 250, 250, 0.04); border: 1px solid rgba(250, 250, 250, 0.08);">
                    <p style="margin:0; font-size:14px; color:#888888; font-weight:500;">👑 Longest Distance</p>
                    <span style="font-size:26px; font-weight:bold; vertical-align:middle;">{pr_dist:.2f} km</span>
                    <span style="font-size:15px; color:#FC4C02; font-weight:600; margin-left:14px; vertical-align:middle;">→ {pr_dist_name}</span>
                </div>
                """, unsafe_allow_html=True)

            with pr_col2:
                st.markdown(f"""
                <div style="padding: 12px; border-radius: 6px; background-color: rgba(250, 250, 250, 0.04); border: 1px solid rgba(250, 250, 250, 0.08);">
                    <p style="margin:0; font-size:14px; color:#888888; font-weight:500;">⚡ Fastest Pace</p>
                    <span style="font-size:26px; font-weight:bold; vertical-align:middle;">{pr_pace_str} min/km</span>
                    <span style="font-size:15px; color:#FC4C02; font-weight:600; margin-left:14px; vertical-align:middle;">→ {pr_pace_name}</span>
                </div>
                """, unsafe_allow_html=True)

            st.divider()

            # Set up consistent color scheme
            color_map = {'Outdoor': '#FC4C02', 'Treadmill': '#6B7280'}

            # --- PLOT 1: Color-Coded Distance Bars ---
            st.subheader("Distance per Run (km)")
            fig_dist = px.bar(
                run_df, 
                x='Date', 
                y='Distance (km)', 
                color='Environment',
                hover_data=['Name', 'Pace (min/km)'], 
                color_discrete_map=color_map
            )
            st.plotly_chart(fig_dist, width='stretch', key="dist_chart")

            # --- PLOT 2: Cumulative Curve ---
            st.subheader("Total Training Volume (Cumulative km)")
            run_df = run_df.sort_values('Date')
            run_df['Cumulative Distance'] = run_df['Distance (km)'].cumsum()
            fig_cum = px.area(run_df, x='Date', y='Cumulative Distance', color_discrete_sequence=['#222222'])
            st.plotly_chart(fig_cum, width='stretch', key="cum_chart")

            # --- PLOT 3: Color-Coded Pace Trend Line ---
            st.subheader("Average Pace Trend (min/km)")
            fig_pace = px.line(
                run_df, 
                x='Date', 
                y='Pace_Decimal', 
                hover_data={'Pace_Decimal': False, 'Pace (min/km)': True, 'Name': True}, 
                markers=True, 
                color_discrete_sequence=['#FC4C02']
            )
            fig_pace.update_yaxes(autorange="reversed", title="Pace (min/km)")
            st.plotly_chart(fig_pace, width='stretch', key="pace_chart")
            
        else:
            st.info("No running records discovered in your latest logs.")
    else:
        st.warning("No data table built.")

# Raw Data Inspection Window
with st.expander("Show Raw Activity Data"):
    if authenticated and 'df' in locals():
        st.write(df)
        