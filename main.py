import streamlit as st
st.title("Smart Railway Crowd Monitoring System")
st.text("safe Journey * Smart management")
railsafe_svg = """
https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSE2VKrQSw-Rls2dEEbKXwxcwM--e7q1uEoNeC1ajuVV-1UMIZkda3VvsM&s=10,
"""

st.logo(railsafe_svg)
def dashboard():
    st.title("")
def analytics():
    st.title("")
def alerts():
    st.title("")
def settings():
    st.title("")

pg = st.navigation([
    st.Page(dashboard, title="Dashboard", icon="🏡"),
    st.Page(analytics, title="Analytics", icon="📊"),
    st.Page(alerts, title="Alerts", icon="🔔"),
    st.Page(settings, title="Settings", icon="⚙️"),
])
col1,col2,col3,col4=st.columns(4)
with col1:
    st.subheader("🧑‍🤝‍🧑 Total people")
    total_people=st.number_input(
        label="people",
        min_value=1,
        max_value=10000,
        
        step =1,
        placeholder="Total people",
        label_visibility="collapsed")
with col2:
    st.subheader("Monitored Platform",icon="🚉")
    monitored_platform=st.number_input(
        label="platform number"
        ,min_value=1,
        max_value=10,
        
        step =1,
        placeholder="select platforms",
        label_visibility="collapsed")

with col3:
    st.subheader("Normal platforms:",icon="✅")
    normal_platform=st.number_input(
        label = "normal platforms",
        min_value=1,
        max_value=4,
        
        step =1,
        placeholder="Select platforms",
        label_visibility="collapsed")
with col4:
    st.subheader("Crowd Alerts",icon="⚠️")
    crowd_alert=st.number_input(
        label="Crowd alerts",
        min_value=1,
        max_value=10000,
        step=1,
        placeholder="Total crowds approx:-",
        label_visibility="collapsed"
        )


