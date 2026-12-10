import streamlit as st
import pandas as pd
import random
import time

st.set_page_config(page_title="HABIBI Bot", page_icon="🤖")
st.title("🤖 HABIBI Bot")
st.write("Grok Meme Coin Trading Desk - LIVE")

# Live prices - simulated
col1, col2, col3 = st.columns(3)
col1.metric("DOGE", f"${random.uniform(0.15, 0.20):.4f}", f"{random.uniform(-2, 5):.2f}%")
col2.metric("PEPE", f"${random.uniform(0.000008, 0.000012):.8f}", f"{random.uniform(-3, 6):.2f}%")
col3.metric("SHIB", f"${random.uniform(0.000015, 0.000025):.8f}", f"{random.uniform(-2, 4):.2f}%")

st.divider()
st.subheader("🏆 Bot Standings")

bots = [
    {"name": "Habibi Alpha", "equity": 1120.50, "status": "IN"},
    {"name": "Habibi Sniper", "equity": 1050.00, "status": "IN"},
    {"name": "Habibi Degen", "equity": 980.00, "status": "IN"},
]
for b in bots:
    st.write(f"**{b['name']}**: ${b['equity']:.2f} - {b['status']}")

st.divider()
st.subheader("📈 Equity Chart")
chart_data = pd.DataFrame({
    "Alpha": [1000, 1020, 1050, 1080, 1120],
    "Sniper": [1000, 1010, 1030, 1040, 1050],
    "Degen": [1000, 990, 970, 960, 980],
})
st.line_chart(chart_data)

equity = st.number_input("Starting Equity ($)", value=1000.0)
if st.button("Run Cycle"):
    st.success(f"Cycle complete! Equity: ${equity:.2f}")
    st.balloons()
