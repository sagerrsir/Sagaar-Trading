# 🔥 SAGAR AI - ALL IN ONE - STREAMLIT SATHI FINAL CODE
import streamlit as st
import yfinance as yf
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="SAGAR AI - Trading App", page_icon="🔥")
st.title("🔥 SAGAR AI - ALL IN ONE")
st.write("1 Code madhe sagla - Button dabla ki ughdel")

# ===== TUZE LEVELS - ROJ SAKALI ITHE BADAL =====
RES = 25809
SUP = 25483
BANK_RES = 64383
BANK_SUP = 64199
# =================================================

# ===== 3 BUTTON - TIME WISE =====
col1, col2, col3 = st.columns(3)

with col1:
    btn_signal = st.button("📱 9:15\nDAILY SIGNAL", use_container_width=True)
with col2:
    btn_bot = st.button("🤖 9:45\nTRADING BOT", use_container_width=True)
with col3:
    btn_money = st.button("💰 SANDHYAKALI\nMONEY PLAN", use_container_width=True)

st.divider()

# ===== BUTTON 1 - CODE B - SIGNAL =====
if btn_signal:
    st.subheader("📱 DAILY SIGNAL - 9:15")
    symbols = {"NIFTY": "^NSEI", "BANKNIFTY": "^NSEBANK", "CRUDE": "CL=F"}
    for name, sym in symbols.items():
        try:
            df = yf.download(sym, period="5d", interval="1d", progress=False)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            df = df.dropna()
            close = float(df['Close'].iloc[-1])
            prev = float(df['Close'].iloc[-2])
            chg = (close-prev)/prev*100
            ema9 = float(df['Close'].ewm(span=9).mean().iloc[-1])
            ema21 = float(df['Close'].ewm(span=21).mean().iloc[-1])
            st.write(f"📊 **{name}: {close:.2f} ({chg:+.2f}%)** | EMA9: {ema9:.2f} | EMA21: {ema21:.2f}")
            if close > ema9 > ema21:
                st.success(f"✅ {name} - STRONG BUY - CE BAGH")
            elif close < ema9 < ema21:
                st.error(f"🔻 {name} - STRONG SELL - PE BAGH")
            else:
                st.warning(f"🟡 {name} - WAIT - SIDEWAYS")
        except Exception as e:
            st.write(f"{name} - Data nahi milala")
    st.info(f"🎯 FINAL: NIFTY {RES} var CE, {SUP} khali PE | BANK {BANK_RES} var BUY, {BANK_SUP} khali SELL | 9:45 aadhi NO TRADE")

# ===== BUTTON 2 - CODE A - BOT =====
elif btn_bot:
    st.subheader("🤖 TRADING BOT - 9:45")
    try:
        df = yf.download("^NSEI", period="1d", interval="5m", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.dropna()
        price = float(df['Close'].iloc[-1])
        now = datetime.now().strftime("%H:%M")
        st.write(f"🕐 VEL: {now} | 📊 NIFTY: **{price:.2f}**")
        st.write(f"🎯 RES: {RES} | SUP: {SUP}")
        if price > RES:
            st.success(f"🟢 CE BUY KAR - ENTRY {price:.2f}")
            st.write(f"🛑 SL: {RES-69:.2f} | 🎯 TGT 1: {price+111:.2f} | TGT 2: {price+211:.2f}")
            st.write("📦 1 Lot - Risk Rs 750")
        elif price < SUP:
            st.error(f"🔴 PE BUY KAR - ENTRY {price:.2f}")
            st.write(f"🛑 SL: {SUP+67:.2f} | 🎯 TGT 1: {price-103:.2f} | TGT 2: {price-183:.2f}")
            st.write("📦 1 Lot - Risk Rs 750")
        else:
            st.warning(f"🟡 WAIT KAR - MADHE AAHE - NO TRADE")
            st.write(f"RES pasun {RES-price:.2f} point | SUP pasun {price-SUP:.2f} point")
    except Exception as e:
        st.write("Data nahi milala - Parat try kar")

# ===== BUTTON 3 - CODE C - MONEY =====
elif btn_money:
    st.subheader("💰 MONEY PLAN - SANDHYAKALI")
    roj_kamav = st.number_input("Roj Trading madhun kiti?", value=500)
    mahina_sip = st.number_input("Mahina SIP la kiti?", value=5000)
    varsh = st.number_input("Kiti Varsh?", value=3)
    mahina_trading = roj_kamav * 20
    varsh_trading = mahina_trading * 12 * varsh
    st.write(f"📈 TRADING: Roj Rs {roj_kamav} x 20 divas = Rs {mahina_trading}/Mahina")
    st.write(f"   {varsh} Varshat: Rs {varsh_trading:,}")
    r = 0.12/12; n = 12*varsh
    sip_total = mahina_sip * (((1+r)**n - 1)/r) * (1+r)
    sip_lavlela = mahina_sip * n
    st.write(f"🏦 SIP: Tu lavshil Rs {sip_lavlela:,} | Total Honar Rs {sip_total:,.0f} | Fayda Rs {sip_total-sip_lavlela:,.0f}")
    total = varsh_trading + sip_total
    st.success(f"🔥 TOTAL {varsh} VARSHANANTAR: Rs {total:,.0f}")
    st.write("⚠️ RULE: Profit cha 50% SIP la tak | Loss zala tar tya divshi parat trade nako")

else:
    st.info("👆 Var 3 Button aahet - Jya velela je pahije te dab - Te khali ughdel")
    st.write("📱 Sakali 9:15 - SIGNAL dab")
    st.write("🤖 9:45 la - BOT dab")
    st.write("💰 Sandhyakali - MONEY PLAN dab")
