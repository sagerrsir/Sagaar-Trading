import streamlit as st
import yfinance as yf
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="SAGAR AI - Purn Market Study", page_icon="🔥")
st.title("🔥 SAGAR AI - PURN MARKET STUDY")
st.write("Sampurn Market - Ekach App madhe")

RES = 25809
SUP = 25483
BANK_RES = 64383
BANK_SUP = 64199

# 4 BUTTON
c1, c2, c3, c4 = st.columns(4)
with c1:
    b1 = st.button("📱 9:15 SIGNAL", use_container_width=True)
with c2:
    b2 = st.button("🤖 9:45 BOT", use_container_width=True)
with c3:
    b3 = st.button("📊 PURN STUDY", use_container_width=True)
with c4:
    b4 = st.button("💰 MONEY PLAN", use_container_width=True)

st.divider()

# ===== 1 - SIGNAL =====
if b1:
    st.subheader("📱 DAILY SIGNAL - 9:15")
    symbols = {"NIFTY": "^NSEI", "BANKNIFTY": "^NSEBANK", "CRUDE": "CL=F", "GOLD": "GC=F", "SILVER": "SI=F", "USDINR": "USDINR=X"}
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
                st.success(f"✅ {name} - STRONG BUY")
            elif close < ema9 < ema21:
                st.error(f"🔻 {name} - STRONG SELL")
            else:
                st.warning(f"🟡 {name} - WAIT")
        except:
            st.write(f"{name} - Data nahi")

# ===== 2 - BOT =====
elif b2:
    st.subheader("🤖 TRADING BOT - 9:45")
    try:
        df = yf.download("^NSEI", period="1d", interval="5m", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.dropna()
        price = float(df['Close'].iloc[-1])
        st.write(f"📊 NIFTY: **{price:.2f}** | RES: {RES} | SUP: {SUP}")
        if price > RES:
            st.success(f"🟢 CE BUY - ENTRY {price:.2f} | SL {RES-69:.2f} | TGT {price+111:.2f} / {price+211:.2f}")
        elif price < SUP:
            st.error(f"🔴 PE BUY - ENTRY {price:.2f} | SL {SUP+67:.2f} | TGT {price-103:.2f} / {price-183:.2f}")
        else:
            st.warning(f"🟡 WAIT - MADHE AAHE - NO TRADE | RES pasun {RES-price:.2f} | SUP pasun {price-SUP:.2f}")
    except:
        st.write("Data nahi milala")

# ===== 3 - PURN MARKET STUDY - NAVIN =====
elif b3:
    st.subheader("📊 PURN MARKET STUDY - SAMPURN")
    st.write("="*30)

    # NIFTY STUDY
    st.markdown("### 1️⃣ NIFTY 50")
    try:
        df = yf.download("^NSEI", period="10d", interval="1d", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.dropna()
        close = float(df['Close'].iloc[-1])
        prev = float(df['Close'].iloc[-2])
        high5 = float(df['High'].tail(5).max())
        low5 = float(df['Low'].tail(5).min())
        chg = (close-prev)/prev*100
        st.write(f"Close: **{close:.2f} ({chg:+.2f}%)** | 5 Divas High: {high5:.2f} | Low: {low5:.2f}")
        st.write(f"RES: {RES} | SUP: {SUP}")
        if close > RES:
            st.success("NIFTY RES var aahe - Bullish - CE bagh")
        elif close < SUP:
            st.error("NIFTY SUP khali aahe - Bearish - PE bagh")
        else:
            st.warning("NIFTY madhe adakla aahe - Sideways - Wait kar")
        # Score
        score = 50
        if close > RES: score = 72
        elif close < SUP: score = 32
        elif close > prev: score = 62
        else: score = 48
        st.progress(score/100)
        st.write(f"**NIFTY SCORE: {score}/100**")
    except:
        st.write("NIFTY Data nahi")

    # BANKNIFTY STUDY
    st.markdown("### 2️⃣ BANKNIFTY")
    try:
        df = yf.download("^NSEBANK", period="10d", interval="1d", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.dropna()
        close = float(df['Close'].iloc[-1])
        prev = float(df['Close'].iloc[-2])
        chg = (close-prev)/prev*100
        st.write(f"Close: **{close:.2f} ({chg:+.2f}%)** | RES: {BANK_RES} | SUP: {BANK_SUP}")
        st.write("⚠️ COURT: PSU Bank var SC Pension Order cha dabav aahe - PSU Bank madhe hath lavu nako")
        st.write("✅ Private Bank / SBI stable aahe - 63,900 khali aala tarach bagh")
        if close > BANK_RES:
            st.success("BANK Bullish - BUY bagh")
        elif close < BANK_SUP:
            st.error("BANK Bearish - SELL bagh")
        else:
            st.warning("BANK Chop Zone madhe - NO TRADE")
    except:
        st.write("BANK Data nahi")

    # CRUDE + GOLD
    st.markdown("### 3️⃣ CRUDE / GOLD / SILVER")
    for name, sym in {"CRUDE": "CL=F", "GOLD": "GC=F", "SILVER": "SI=F"}.items():
        try:
            df = yf.download(sym, period="5d", interval="1d", progress=False)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            df = df.dropna()
            close = float(df['Close'].iloc[-1])
            prev = float(df['Close'].iloc[-2])
            chg = (close-prev)/prev*100
            st.write(f"**{name}: {close:.2f} ({chg:+.2f}%)**")
        except:
            st.write(f"{name} Data nahi")
    st.write("🛢️ CRUDE khali rahila tar India sathi changla - OMC / Paint / Airline la fayda")
    st.write("🥇 GOLD vadhla tar Market madhe bhiti aahe - Safe Haven")

    # GIFT + FINAL PLAN
    st.markdown("### 4️⃣ GIFT NIFTY + FINAL PLAN")
    st.write("GIFT NIFTY sakali 7 vajta check kar - Jar +100 asel tar Gap-Up, -100 asel tar Gap-Down")
    st.write("**TUZA FINAL PLAN - 9:45 CHA RULE:**")
    st.success(f"NIFTY {RES} var gela tar CE BUY - SL {RES-69} - TGT {RES+111} / {RES+211}")
    st.error(f"NIFTY {SUP} khali gela tar PE BUY - SL {SUP+67} - TGT {SUP-103} / {SUP-183}")
    st.warning(f"NIFTY {SUP} - {RES} madhe asel tar NO TRADE - 1 ch Trade - Dusra nako")
    st.info("⚠️ He educational study aahe - SEBI advice nahi - SL lavach - Profit cha 50% SIP la tak")

# ===== 4 - MONEY =====
elif b4:
    st.subheader("💰 MONEY PLAN")
    roj = st.number_input("Roj Trading madhun kiti?", value=500)
    sip = st.number_input("Mahina SIP la kiti?", value=5000)
    varsh = st.number_input("Kiti Varsh?", value=3)
    m_trad = roj*20
    v_trad = m_trad*12*varsh
    st.write(f"📈 TRADING: Rs {m_trad}/Mahina | {varsh} Varshat Rs {v_trad:,}")
    r=0.12/12; n=12*varsh
    sip_tot = sip*(((1+r)**n -1)/r)*(1+r)
    st.write(f"🏦 SIP: Lavshil Rs {sip*n:,} | Total Rs {sip_tot:,.0f}")
    st.success(f"🔥 TOTAL {varsh} VARSHANANTAR: Rs {v_trad+sip_tot:,.0f}")

else:
    st.info("👆 Var 4 Button aahet - PURN STUDY sathi 3rd Button dab")
    st.write("📱 9:15 - SIGNAL")
    st.write("🤖 9:45 - BOT")
    st.write("📊 PURN STUDY - NIFTY + BANK + CRUDE + GOLD + GIFT + FINAL PLAN")
    st.write("💰 MONEY PLAN")
