import streamlit as st
import yfinance as yf
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="SAGAR AI - Time Strategy", page_icon="🔥", layout="wide")
st.title("🔥 SAGAR AI - 9:15 / 9:30 / 9:45 STRATEGY")
st.write("Pratek Velechi Vegli Strategy + Pratek Share chi Analysis + BUY/SELL")

# ===== LEVELS - ROJ SAKALI ITHE BADAL =====
RES = 25809
SUP = 25483
BANK_RES = 64383
BANK_SUP = 64199
SENSEX_RES = 85000
SENSEX_SUP = 84200

# ===== SHARE LIST =====
NIFTY50 = {"RELIANCE":"RELIANCE.NS","HDFCBANK":"HDFCBANK.NS","ICICIBANK":"ICICIBANK.NS","INFY":"INFY.NS","TCS":"TCS.NS","BHARTIARTL":"BHARTIARTL.NS","ITC":"ITC.NS","SBIN":"SBIN.NS","LT":"LT.NS","HCLTECH":"HCLTECH.NS","TITAN":"TITAN.NS","AXISBANK":"AXISBANK.NS","KOTAKBANK":"KOTAKBANK.NS","SUNPHARMA":"SUNPHARMA.NS","MARUTI":"MARUTI.NS","ULTRACEMCO":"ULTRACEMCO.NS","NTPC":"NTPC.NS","ONGC":"ONGC.NS","POWERGRID":"POWERGRID.NS","M&M":"M&M.NS","TATAMOTORS":"TATAMOTORS.NS","TATASTEEL":"TATASTEEL.NS","JSWSTEEL":"JSWSTEEL.NS","ADANIENT":"ADANIENT.NS","ADANIPORTS":"ADANIPORTS.NS","ASIANPAINT":"ASIANPAINT.NS","BAJFINANCE":"BAJFINANCE.NS","NESTLEIND":"NESTLEIND.NS","HINDUNILVR":"HINDUNILVR.NS","GRASIM":"GRASIM.NS","COALINDIA":"COALINDIA.NS","BPCL":"BPCL.NS","HINDALCO":"HINDALCO.NS","DIVISLAB":"DIVISLAB.NS","DRREDDY":"DRREDDY.NS","CIPLA":"CIPLA.NS","APOLLOHOSP":"APOLLOHOSP.NS","TECHM":"TECHM.NS","WIPRO":"WIPRO.NS","TATACONSUM":"TATACONSUM.NS","EICHERMOT":"EICHERMOT.NS","HEROMOTOCO":"HEROMOTOCO.NS","BRITANNIA":"BRITANNIA.NS","SHRIRAMFIN":"SHRIRAMFIN.NS","BEL":"BEL.NS","TRENT":"TRENT.NS","JIOFIN":"JIOFIN.NS","LICI":"LICI.NS","BAJAJFINSV":"BAJAJFINSV.NS","TATAPOWER":"TATAPOWER.NS"}
BANKNIFTY = {"HDFCBANK":"HDFCBANK.NS","ICICIBANK":"ICICIBANK.NS","SBIN":"SBIN.NS","AXISBANK":"AXISBANK.NS","KOTAKBANK":"KOTAKBANK.NS","PNB":"PNB.NS","BANKBARODA":"BANKBARODA.NS","CANBK":"CANBK.NS","UNIONBANK":"UNIONBANK.NS","IDFCFIRSTB":"IDFCFIRSTB.NS","FEDERALBNK":"FEDERALBNK.NS","AUBANK":"AUBANK.NS"}
SENSEX = {"RELIANCE":"RELIANCE.NS","HDFCBANK":"HDFCBANK.NS","ICICIBANK":"ICICIBANK.NS","INFY":"INFY.NS","TCS":"TCS.NS","BHARTIARTL":"BHARTIARTL.NS","ITC":"ITC.NS","SBIN":"SBIN.NS","LT":"LT.NS","HCLTECH":"HCLTECH.NS","TITAN":"TITAN.NS","AXISBANK":"AXISBANK.NS","KOTAKBANK":"KOTAKBANK.NS","SUNPHARMA":"SUNPHARMA.NS","MARUTI":"MARUTI.NS","ULTRACEMCO":"ULTRACEMCO.NS","NTPC":"NTPC.NS","ONGC":"ONGC.NS","POWERGRID":"POWERGRID.NS","M&M":"M&M.NS","TATAMOTORS":"TATAMOTORS.NS","TATASTEEL":"TATASTEEL.NS","JSWSTEEL":"JSWSTEEL.NS","ADANIPORTS":"ADANIPORTS.NS","ASIANPAINT":"ASIANPAINT.NS","BAJFINANCE":"BAJFINANCE.NS","HINDUNILVR":"HINDUNILVR.NS","NESTLEIND":"NESTLEIND.NS","TECHM":"TECHM.NS","BEL":"BEL.NS"}

# ===== FUNCTION - SHARE LIST + TIME STRATEGY =====
def get_signal(close, ema9, ema21):
    if close > ema9 > ema21:
        return "🟢 BUY", f"BUY - Entry {close:.2f} | SL {close*0.99:.2f} | TGT {close*1.02:.2f}"
    elif close < ema9 < ema21:
        return "🔴 SELL", f"SELL - Entry {close:.2f} | SL {close*1.01:.2f} | TGT {close*0.98:.2f}"
    else:
        return "🟡 WAIT", "WAIT - Sideways - Trade nako"

def show_list(title, d):
    st.subheader(title)
    search = st.text_input(f"{title} - Search", key=title)
    rows=[]
    for name, sym in d.items():
        if search and search.upper() not in name:
            continue
        try:
            df = yf.download(sym, period="5d", interval="1d", progress=False)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            df=df.dropna()
            if len(df)<2: continue
            close=float(df['Close'].iloc[-1]); prev=float(df['Close'].iloc[-2]); chg=(close-prev)/prev*100
            ema9=float(df['Close'].ewm(span=9).mean().iloc[-1]); ema21=float(df['Close'].ewm(span=21).mean().iloc[-1])
            sig, plan = get_signal(close, ema9, ema21)
            rows.append({"Share":name,"Bhav":round(close,2),"Vadla %":round(chg,2),"Signal":sig,"BUY/SELL Plan":plan})
        except: continue
    if rows:
        df2=pd.DataFrame(rows).sort_values(by="Vadla %", ascending=False)
        st.dataframe(df2, use_container_width=True, hide_index=True)
        st.write("🔥 TOP 3 VADLELE:")
        for _, r in df2.head(3).iterrows():
            st.success(f"{r['Share']} - {r['Vadla %']}% - {r['Signal']} - {r['BUY/SELL Plan']}")
        st.write("🔻 TOP 3 PADLELE:")
        for _, r in df2.tail(3).iterrows():
            st.error(f"{r['Share']} - {r['Vadla %']}% - {r['Signal']} - {r['BUY/SELL Plan']}")

def show_time_strategy(time_label):
    st.subheader(f"⏰ {time_label} CHI STRATEGY")
    now = datetime.now().strftime("%H:%M")
    st.write(f"Aata Vel: {now} | Tu {time_label} cha Button dabalas")
    try:
        df = yf.download("^NSEI", period="1d", interval="5m", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df=df.dropna()
        price=float(df['Close'].iloc[-1])
        st.write(f"📊 NIFTY: **{price:.2f}** | RES: {RES} | SUP: {SUP}")
        st.write(f"🏦 BANKNIFTY RES: {BANK_RES} | SUP: {BANK_SUP} | SENSEX RES: {SENSEX_RES} | SUP: {SENSEX_SUP}")
    except:
        price=0
        st.write("Data nahi - Parat try kar")
        return

    if time_label=="9:15 - PRE-MARKET":
        st.info("🎯 9:15 LA KAY KARAYCHA - FAKT BAGHAYCHA - TRADE NAKO!")
        st.write("1. GIFT NIFTY bagh - +100 asel tar Gap-Up, -100 asel tar Gap-Down, 0 javal asel tar Flat")
        st.write("2. Kalcha Close bagh - NIFTY 25,931 - Tyachya var ughadla tar Bullish, khali tar Bearish")
        st.write("3. Aajche Level lihun ghe - RES 25809, SUP 25483 - Hya shivay trade nako")
        st.write("4. News bagh - Court / Govt / Crude - PSU Bank var dabav aahe ka?")
        st.warning("🚫 9:15 LA TRADE GHETLAS TAR 90% LOSS HONAR - Fakt Plan banav!")
        st.write("**9:15 CHA PLAN:**")
        st.success(f"Jar Gap-Up ne {RES} var ughadla tar - 9:45 paryant vaat bagh - Mag CE bagh")
        st.error(f"Jar Gap-Down ne {SUP} khali ughadla tar - 9:45 paryant vaat bagh - Mag PE bagh")
        st.warning(f"Jar {SUP}-{RES} madhe ughadla tar - Sideways - 9:45 paryant kahi karu nako")

    elif time_label=="9:30 - OPENING":
        st.info("🎯 9:30 LA KAY KARAYCHA - OPENING BAGHAYCHA - PAN TRADE NAKO - FAKE MOVE ASTO!")
        st.write("1. Opening 15 min madhe Market khota move deto - Loka fasavtat")
        st.write("2. 9:15 te 9:30 - Candle bagh - Var geli ka khali geli?")
        st.write("3. Volume bagh - Volume kami asel tar Fake Breakout aahe")
        if price > RES:
            st.success(f"9:30 la NIFTY {RES} var aahe - Pan aata gheu nako! 9:45 chi candle Close hou de - Jar 9:45 la pan var rahila tarach CE ghe!")
        elif price < SUP:
            st.error(f"9:30 la NIFTY {SUP} khali aahe - Pan aata gheu nako! 9:45 chi candle Close hou de - Jar khali rahila tarach PE ghe!")
        else:
            st.warning(f"9:30 la NIFTY {SUP}-{RES} madhe aahe - Sideways - 9:45 paryant vaat bagh - Trade nako!")
        st.write("**9:30 CHA RULE:** 15 min candle purn hou de - Adhuri candle var trade nako!")

    elif time_label=="9:45 - CONFIRMATION - KHARA TRADE":
        st.success("🎯 9:45 - KHARA TRADE ITHECH - CONFIRMATION ZALA!")
        st.write("15 min candle Close zali - Aata khara signal aala!")
        if price > RES:
            st.success(f"🟢 CONFIRM - CE BUY KAR - 15 min candle {RES} var Close zali!")
            st.write(f"**ENTRY:** {price:.2f} javal | **SL:** {RES-69:.2f} | **TGT 1:** {price+111:.2f} (50% baher) | **TGT 2:** {price+211:.2f}")
            st.write("📦 NIFTY - 1 Lot | BANK - 1 Lot | SENSEX - 1 Lot - Jast nako!")
            st.write("**BUY STRATEGY:** CE ghetlyavar SL lagech lav - Target aala ki 50% baher ye - Ulla Trailing SL lav")
        elif price < SUP:
            st.error(f"🔴 CONFIRM - PE BUY KAR - 15 min candle {SUP} khali Close zali!")
            st.write(f"**ENTRY:** {price:.2f} javal | **SL:** {SUP+67:.2f} | **TGT 1:** {price-103:.2f} (50% baher) | **TGT 2:** {price-183:.2f}")
            st.write("📦 NIFTY - 1 Lot | BANK - 1 Lot | SENSEX - 1 Lot")
            st.write("**BUY STRATEGY:** PE ghetlyavar SL lagech lav - Target aala ki baher ye")
        else:
            st.warning(f"🟡 NO TRADE - NIFTY {SUP}-{RES} madhe adakla aahe - Confirmation nahi aala!")
            st.write("**STRATEGY:** Aaj sutti ghe - Paise vachavne mhanje kamavne - Udya parat bagh!")
            st.write("Jar jabardasti trade ghetlas tar paisa janar!")
        st.write("---")
        st.write("**9:45 NANTARCHI PRATEK SHARE CHI STRATEGY - Khali List bagh - Je Share BUY Signal detay te ch ghe!**")
        show_list("📈 9:45 NANTAR - NIFTY 50 - KONTA SHARE BUY KARAYCHA?", NIFTY50)

# ===== BUTTONS =====
c1,c2,c3,c4,c5,c6 = st.columns(6)
with c1: b915 = st.button("⏰ 9:15 PRE-MARKET", use_container_width=True)
with c2: b930 = st.button("⏰ 9:30 OPENING", use_container_width=True)
with c3: b945 = st.button("🔥 9:45 CONFIRM", use_container_width=True)
with c4: b_nifty = st.button("📈 NIFTY 50", use_container_width=True)
with c5: b_bank = st.button("🏦 BANK", use_container_width=True)
with c6: b_sensex = st.button("📊 SENSEX", use_container_width=True)

st.divider()

if b915:
    show_time_strategy("9:15 - PRE-MARKET")
elif b930:
    show_time_strategy("9:30 - OPENING")
elif b945:
    show_time_strategy("9:45 - CONFIRMATION - KHARA TRADE")
elif b_nifty:
    show_list("📈 NIFTY 50 - SAGLE SHARES", NIFTY50)
elif b_bank:
    show_list("🏦 BANK NIFTY - 12 BANKS", BANKNIFTY)
elif b_sensex:
    show_list("📊 SENSEX - 30 SHARES", SENSEX)
else:
    st.info("👆 Var 6 Button aahet - Velenusar dab")
    st.write("⏰ **9:15** dabla - Pre-Market Analysis + Plan - Trade Nako")
    st.write("⏰ **9:30** dabla - Opening Analysis - Fake Move pasun vach - Trade Nako")
    st.write("🔥 **9:45** dabla - Confirmation + Khara BUY/SELL + Pratek Share chi Strategy - ITHECH TRADE!")
    st.write("📈 **NIFTY 50 / BANK / SENSEX** dabla - Saglya Share chi List + Kiti Vadla + BUY/SELL Plan")
