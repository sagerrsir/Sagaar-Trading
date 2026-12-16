import streamlit as st
import yfinance as yf
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="SAGAR AI - All Shares", page_icon="🔥", layout="wide")
st.title("🔥 SAGAR AI - SAGLE SHARES - BUY / SELL")
st.write("NIFTY 50 + BANK NIFTY + SENSEX - Pratek Share - Kiti Vadla + BUY/SELL")

RES = 25809
SUP = 25483
BANK_RES = 64383
BANK_SUP = 64199

# ===== SHARE LIST - NSE TICKER =====
NIFTY50 = {
"RELIANCE": "RELIANCE.NS", "HDFCBANK": "HDFCBANK.NS", "ICICIBANK": "ICICIBANK.NS",
"INFY": "INFY.NS", "TCS": "TCS.NS", "BHARTIARTL": "BHARTIARTL.NS",
"ITC": "ITC.NS", "SBIN": "SBIN.NS", "LICI": "LICI.NS",
"LT": "LT.NS", "HCLTECH": "HCLTECH.NS", "TITAN": "TITAN.NS",
"AXISBANK": "AXISBANK.NS", "KOTAKBANK": "KOTAKBANK.NS", "SUNPHARMA": "SUNPHARMA.NS",
"MARUTI": "MARUTI.NS", "ULTRACEMCO": "ULTRACEMCO.NS", "NTPC": "NTPC.NS",
"ONGC": "ONGC.NS", "POWERGRID": "POWERGRID.NS", "M&M": "M&M.NS",
"TATAMOTORS": "TATAMOTORS.NS", "TATASTEEL": "TATASTEEL.NS", "JSWSTEEL": "JSWSTEEL.NS",
"ADANIENT": "ADANIENT.NS", "ADANIPORTS": "ADANIPORTS.NS", "ASIANPAINT": "ASIANPAINT.NS",
"BAJFINANCE": "BAJFINANCE.NS", "BAJAJFINSV": "BAJAJFINSV.NS", "NESTLEIND": "NESTLEIND.NS",
"HINDUNILVR": "HINDUNILVR.NS", "GRASIM": "GRASIM.NS", "COALINDIA": "COALINDIA.NS",
"BPCL": "BPCL.NS", "HINDALCO": "HINDALCO.NS", "DIVISLAB": "DIVISLAB.NS",
"DRREDDY": "DRREDDY.NS", "CIPLA": "CIPLA.NS", "APOLLOHOSP": "APOLLOHOSP.NS",
"TECHM": "TECHM.NS", "WIPRO": "WIPRO.NS", "TATACONSUM": "TATACONSUM.NS",
"EICHERMOT": "EICHERMOT.NS", "HEROMOTOCO": "HEROMOTOCO.NS", "BRITANNIA": "BRITANNIA.NS",
"SHRIRAMFIN": "SHRIRAMFIN.NS", "BEL": "BEL.NS", "TRENT": "TRENT.NS", "JIOFIN": "JIOFIN.NS"
}
BANKNIFTY = {
"HDFCBANK": "HDFCBANK.NS", "ICICIBANK": "ICICIBANK.NS", "SBIN": "SBIN.NS",
"AXISBANK": "AXISBANK.NS", "KOTAKBANK": "KOTAKBANK.NS", "PNB": "PNB.NS",
"BANKBARODA": "BANKBARODA.NS", "CANBK": "CANBK.NS", "UNIONBANK": "UNIONBANK.NS",
"IDFCFIRSTB": "IDFCFIRSTB.NS", "FEDERALBNK": "FEDERALBNK.NS", "AUBANK": "AUBANK.NS"
}
SENSEX = {
"RELIANCE": "RELIANCE.NS", "HDFCBANK": "HDFCBANK.NS", "ICICIBANK": "ICICIBANK.NS",
"INFY": "INFY.NS", "TCS": "TCS.NS", "BHARTIARTL": "BHARTIARTL.NS",
"ITC": "ITC.NS", "SBIN": "SBIN.NS", "LT": "LT.NS", "HCLTECH": "HCLTECH.NS",
"TITAN": "TITAN.NS", "AXISBANK": "AXISBANK.NS", "KOTAKBANK": "KOTAKBANK.NS",
"SUNPHARMA": "SUNPHARMA.NS", "MARUTI": "MARUTI.NS", "ULTRACEMCO": "ULTRACEMCO.NS",
"NTPC": "NTPC.NS", "ONGC": "ONGC.NS", "POWERGRID": "POWERGRID.NS",
"M&M": "M&M.NS", "TATAMOTORS": "TATAMOTORS.NS", "TATASTEEL": "TATASTEEL.NS",
"JSWSTEEL": "JSWSTEEL.NS", "ADANIPORTS": "ADANIPORTS.NS", "ASIANPAINT": "ASIANPAINT.NS",
"BAJFINANCE": "BAJFINANCE.NS", "HINDUNILVR": "HINDUNILVR.NS", "NESTLEIND": "NESTLEIND.NS",
"TECHM": "TECHM.NS", "BEL": "BEL.NS"
}

# ===== FUNCTION - SHARE CHA DATA + BUY/SELL =====
def show_share_list(title, share_dict):
    st.subheader(title)
    st.write(f"Total Shares: {len(share_dict)} | Khali pratek share samor BUY/SELL bagh")
    # Search
    search = st.text_input(f"{title} madhe Search kar - Naav tak", key=title)
    rows = []
    for name, sym in share_dict.items():
        if search and search.upper() not in name:
            continue
        try:
            df = yf.download(sym, period="5d", interval="1d", progress=False)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            df = df.dropna()
            if len(df) < 2:
                continue
            close = float(df['Close'].iloc[-1])
            prev = float(df['Close'].iloc[-2])
            chg = (close-prev)/prev*100
            ema9 = float(df['Close'].ewm(span=9).mean().iloc[-1])
            ema21 = float(df['Close'].ewm(span=21).mean().iloc[-1])
            if close > ema9 > ema21:
                signal = "🟢 BUY"
                action = f"BUY - Entry {close:.2f} | SL {close*0.99:.2f} | TGT {close*1.02:.2f}"
            elif close < ema9 < ema21:
                signal = "🔴 SELL"
                action = f"SELL - Entry {close:.2f} | SL {close*1.01:.2f} | TGT {close*0.98:.2f}"
            else:
                signal = "🟡 WAIT"
                action = "WAIT - Sideways - Trade nako"
            rows.append({"Share": name, "Bhav": round(close,2), "Vadla/Padla %": round(chg,2), "EMA9": round(ema9,2), "EMA21": round(ema21,2), "Signal": signal, "BUY/SELL Plan": action})
        except:
            continue
    if rows:
        df_show = pd.DataFrame(rows)
        # Sort - Jast vadlele var
        df_show = df_show.sort_values(by="Vadla/Padla %", ascending=False)
        st.dataframe(df_show, use_container_width=True, hide_index=True)
        # Top 3
        st.write("🔥 **AAJCHE TOP 3 VADLELE:**")
        for i, r in df_show.head(3).iterrows():
            st.success(f"{r['Share']} - {r['Vadla/Padla %']}% - {r['Signal']} - {r['BUY/SELL Plan']}")
        st.write("🔻 **AAJCHE TOP 3 PADLELE:**")
        for i, r in df_show.tail(3).iterrows():
            st.error(f"{r['Share']} - {r['Vadla/Padla %']}% - {r['Signal']} - {r['BUY/SELL Plan']}")
        # Ek Share nivadun detail
        st.markdown("### 👇 EK SHARE NIVAD - TYACHA FULL BUY/SELL PLAN BAGH")
        sel = st.selectbox(f"{title} - Share Nivad", list(share_dict.keys()), key=f"sel_{title}")
        row = df_show[df_show['Share']==sel]
        if not row.empty:
            r = row.iloc[0]
            st.info(f"**{r['Share']}** - Bhav Rs {r['Bhav']} - {r['Vadla/Padla %']}% - {r['Signal']}")
            st.write(f"**PLAN:** {r['BUY/SELL Plan']}")
            st.write("⚠️ 1 Lot ch ghe - SL lavlyashivay trade nako")
    else:
        st.write("Data yetoy - 10 sec thamb - Parat try kar")

# ===== 5 BUTTON =====
c1,c2,c3,c4,c5 = st.columns(5)
with c1: b_nifty = st.button("📈 NIFTY 50", use_container_width=True)
with c2: b_bank = st.button("🏦 BANK NIFTY", use_container_width=True)
with c3: b_sensex = st.button("📊 SENSEX", use_container_width=True)
with c4: b_study = st.button("📋 PURN STUDY", use_container_width=True)
with c5: b_money = st.button("💰 MONEY", use_container_width=True)

st.divider()

if b_nifty:
    show_share_list("📈 NIFTY 50 - SAGLE 50 SHARES", NIFTY50)
elif b_bank:
    show_share_list("🏦 BANK NIFTY - 12 BANKS", BANKNIFTY)
elif b_sensex:
    show_share_list("📊 SENSEX - 30 SHARES", SENSEX)
elif b_study:
    st.subheader("📋 PURN MARKET STUDY")
    st.write(f"NIFTY RES: {RES} | SUP: {SUP} | BANK RES: {BANK_RES} | SUP: {BANK_SUP}")
    st.success(f"NIFTY {RES} var CE - SL {RES-69} - TGT {RES+111}")
    st.error(f"NIFTY {SUP} khali PE - SL {SUP+67} - TGT {SUP-103}")
    st.warning(f"MADHE ASEL TAR NO TRADE - Fakt 1 Trade")
    st.write("⚠️ COURT: PSU Bank var SC Pension Order cha dabav - PSU Bank madhe hath lavu nako")
    st.write("🛢️ CRUDE khali rahila tar OMC / Paint la fayda")
elif b_money:
    st.subheader("💰 MONEY PLAN")
    roj = st.number_input("Roj kiti?", value=500)
    sip = st.number_input("Mahina SIP?", value=5000)
    varsh = st.number_input("Kiti Varsh?", value=3)
    m_trad = roj*20
    v_trad = m_trad*12*varsh
    r=0.12/12; n=12*varsh
    sip_tot = sip*(((1+r)**n -1)/r)*(1+r)
    st.success(f"TOTAL {varsh} Varshat: Rs {v_trad+sip_tot:,.0f}")
else:
    st.info("👆 Var 5 Button aahet - Je pahije te dab")
    st.write("📈 NIFTY 50 dabla - 50 share chi list + kiti vadla + BUY/SELL")
    st.write("🏦 BANK NIFTY dabla - 12 Bank chi list")
    st.write("📊 SENSEX dabla - 30 share chi list")
    st.write("📋 PURN STUDY dabla - Market cha full plan")
    st.write("💰 MONEY dabla - Paisa kiti honar")
    st.write("🔍 Pratek list madhe var Search pan aahe - Naav takla ki toch share yeil")
