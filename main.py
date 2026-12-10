import streamlit as st

st.set_page_config(page_title="HABIBI Bot", page_icon="🤖")
st.title("🤖 HABIBI Bot")
st.write("Grok Meme Coin Trading Desk")

st.success("Your HABIBI Bot is LIVE on Streamlit!")

equity = st.number_input("Starting Equity ($)", value=1000.0)
if st.button("Run Cycle"):
    st.write(f"Equity: ${equity:.2f}")
    st.write("Bot 1: $1,050.00 - IN")
    st.write("Bot 2: $980.00 - IN")
    st.write("Bot 3: $1,120.00 - IN")
    st.balloons()

st.info("Next step: we go connect am to real backend later.")
