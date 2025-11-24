# app.py
import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Smart City MVP", layout="wide")
st.title("🌆 Smart City MVP")

# -----------------------------
# 1️⃣ HeatMap of City Issues
# -----------------------------
st.header("1️⃣ HeatMap of City Issues")
city_data = pd.DataFrame({
    'Neighborhood': ['Al Yasmin', 'Al Narjes', 'Al Rawdah'],
    'Issue Level': [90, 60, 30],  # 0-100
    'Latitude': [24.7136, 24.7150, 24.7120],
    'Longitude': [46.6753, 46.6800, 46.6700]
})

m = folium.Map(location=[24.7136, 46.6753], zoom_start=13)
for _, row in city_data.iterrows():
    if row['Issue Level'] > 75:
        color = 'red'
    elif row['Issue Level'] > 40:
        color = 'orange'
    else:
        color = 'green'
    folium.CircleMarker(
        location=[row['Latitude'], row['Longitude']],
        radius=15,
        color=color,
        fill=True,
        fill_opacity=0.6,
        popup=f"{row['Neighborhood']}: {row['Issue Level']}%"
    ).add_to(m)

st_folium(m, width=700, height=400)

# -----------------------------
# 2️⃣ Repair Predictions
# -----------------------------
st.header("2️⃣ Repair Predictions")
repairs = pd.DataFrame({
    'Item': ['Road pothole', 'Street light', 'Sewer blockage'],
    'Expected Duration': ['2 days', '1 day', '3 days'],
    'Cost (SAR)': [450, 200, 700],
    'Responsible Dept': ['Amanat Riyadh']*3,
    'Risk %': [75, 40, 80]
})
st.dataframe(repairs)

# -----------------------------
# 3️⃣ Citizen Rewards - Green Points
# -----------------------------
st.header("3️⃣ Citizen Rewards - Green Points")
citizen_points = pd.DataFrame({
    'Action': ['Valid report', 'Small contribution', 'Recycling'],
    'Points': [20, 50, 10]
})
st.dataframe(citizen_points)

st.subheader("Add your points")
action = st.selectbox("Select your action", citizen_points['Action'])
if st.button("Add Points"):
    points = citizen_points[citizen_points['Action']==action]['Points'].values[0]
    st.success(f"Added {points} points for '{action}'!")

# -----------------------------
# 4️⃣ Predictive AI Alerts
# -----------------------------
st.header("4️⃣ Predictive AI Alerts")
alerts = pd.DataFrame({
    'Location': ['Al Yasmin', 'Al Rawdah'],
    'Predicted Issue': ['Potholes in 2 months', 'Traffic congestion'],
    'Probability %': [80, 65]
})
st.dataframe(alerts)

# -----------------------------
# 5️⃣ AI Insight Assistant (Reports)
# -----------------------------
st.header("5️⃣ AI Insight Assistant Reports")
insight_data = pd.DataFrame({
    'Neighborhood': ['Al Yasmin', 'Al Narjes', 'Al Rawdah'],
    'Cleanliness': [87, 73, 92],
    'Pollution Level': ['Low', 'Medium', 'Low'],
    'Annual Repair Cost (SAR)': [1200, 1500, 900]
})
st.dataframe(insight_data)
st.write("💡 Future version: Generate analytics reports and AI insights automatically.")

# -----------------------------
# 6️⃣ Quality of Life by Neighborhood
# -----------------------------
st.header("6️⃣ Quality of Life Scores")
qol = pd.DataFrame({
    'Neighborhood': ['Al Yasmin', 'Al Narjes', 'Al Rawdah'],
    'Cleanliness %': [87, 73, 92],
    'Maintenance %': [90, 70, 95],
    'Citizen Participation %': [80, 65, 90]
})
st.dataframe(qol)

# -----------------------------
# Footer
# -----------------------------
st.write("💡 This mini-app demonstrates a simplified Smart City MVP with HeatMap, Repair Predictions, Citizen Rewards, and Predictive Alerts.")
st.write("💡 Full version can include Digital Twin, Absher integration, and advanced AI analytics in the future.")