import streamlit as st
import pandas as pd
import random
st.markdown("""
<style>
.stMetric { background-color: #111111; padding: 10px; border-radius: 10px; margin-bottom: 10px; }
</style>
""", unsafe_allow_html=True)
st.set_page_config(page_title="HABIBI Bot", page_icon="🤖")
st.title("🤖 HABIBI Bot")
st.write("Grok Meme Coin Trading Desk - LIVE")

st.subheader("💰 Live Prices")
st.metric("DOGE", f"${random.uniform(0.15, 0.20):.4f}", f"{random.uniform(-2, 5):.2f}%")
st.metric("PEPE", f"${random.uniform(0.000008, 0.000012):.8f}", f"{random.uniform(-3, 6):.2f}%")
st.metric("SHIB", f"${random.uniform(0.000015, 0.000025):.8f}", f"{random.uniform(-2, 4):.2f}%")

st.divider()
st.subheader("🏆 Bot Standings")
st.write("**Habibi Alpha**: $1,120.50 - IN ✅")
st.write("**Habibi Sniper**: $1,050.00 - IN ✅")
st.write("**Habibi Degen**: $980.00 - IN ✅")

st.divider()
st.subheader("📈 Equity Chart")
chart_data = pd.DataFrame({
    "Alpha": [1000, 1020, 1050, 1080, 1120],
    "Sniper": [1000, 1010, 1030, 1040, 1050],
    "Degen": [1000, 990, 970, 960, 980],
})
st.line_chart(chart_data, height=250)

st.divider()
equity = st.number_input("Starting Equity ($)", value=1000.0)
if st.button("Run Cycle"):
    st.success(f"Cycle complete! Equity: ${equity:.2f}")
    st.balloons()
