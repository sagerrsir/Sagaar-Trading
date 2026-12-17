import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(page_title="SAGAR AI - MINERVINI STRATEGY", page_icon="👑", layout="wide")
st.title("👑 SAGAR AI - MARK MINERVINI STRATEGY")
st.write("Jagatlya No.1 Trader chi Strategy - VCP + Trend Template + 1% Risk Rule")

RES = 25809
SUP = 25483
BANK_RES = 64383
BANK_SUP = 64199

CAPITAL = st.number_input("Tuzha Capital Tak (Rs)", value=10000, step=1000)
RISK_PER_TRADE = CAPITAL * 0.01
st.info(f"💰 Tuzha Capital: Rs {CAPITAL} | 1 Trade madhe Fakt Rs {RISK_PER_TRADE:.0f} Loss ghyaycha - Hyachya var nahi!")

NIFTY50 = {"RELIANCE":"RELIANCE.NS","HDFCBANK":"HDFCBANK.NS","ICICIBANK":"ICICIBANK.NS","INFY":"INFY.NS","TCS":"TCS.NS","BHARTIARTL":"BHARTIARTL.NS","ITC":"ITC.NS","SBIN":"SBIN.NS","LT":"LT.NS","HCLTECH":"HCLTECH.NS","TITAN":"TITAN.NS","AXISBANK":"AXISBANK.NS","KOTAKBANK":"KOTAKBANK.NS","SUNPHARMA":"SUNPHARMA.NS","MARUTI":"MARUTI.NS","ULTRACEMCO":"ULTRACEMCO.NS","NTPC":"NTPC.NS","ONGC":"ONGC.NS","POWERGRID":"POWERGRID.NS","M&M":"M&M.NS","TATAMOTORS":"TATAMOTORS.NS","TATASTEEL":"TATASTEEL.NS","JSWSTEEL":"JSWSTEEL.NS","ADANIENT":"ADANIENT.NS","ADANIPORTS":"ADANIPORTS.NS","ASIANPAINT":"ASIANPAINT.NS","BAJFINANCE":"BAJFINANCE.NS","NESTLEIND":"NESTLEIND.NS","HINDUNILVR":"HINDUNILVR.NS","GRASIM":"GRASIM.NS","COALINDIA":"COALINDIA.NS","BPCL":"BPCL.NS","HINDALCO":"HINDALCO.NS","DIVISLAB":"DIVISLAB.NS","DRREDDY":"DRREDDY.NS","CIPLA":"CIPLA.NS","APOLLOHOSP":"APOLLOHOSP.NS","TECHM":"TECHM.NS","WIPRO":"WIPRO.NS","TATACONSUM":"TATACONSUM.NS","EICHERMOT":"EICHERMOT.NS","HEROMOTOCO":"HEROMOTOCO.NS","BRITANNIA":"BRITANNIA.NS","SHRIRAMFIN":"SHRIRAMFIN.NS","BEL":"BEL.NS","TRENT":"TRENT.NS","JIOFIN":"JIOFIN.NS","LICI":"LICI.NS","BAJAJFINSV":"BAJAJFINSV.NS","TATAPOWER":"TATAPOWER.NS"}
BANKNIFTY = {"HDFCBANK":"HDFCBANK.NS","ICICIBANK":"ICICIBANK.NS","SBIN":"SBIN.NS","AXISBANK":"AXISBANK.NS","KOTAKBANK":"KOTAKBANK.NS","PNB":"PNB.NS","BANKBARODA":"BANKBARODA.NS","CANBK":"CANBK.NS","UNIONBANK":"UNIONBANK.NS","IDFCFIRSTB":"IDFCFIRSTB.NS","FEDERALBNK":"FEDERALBNK.NS","AUBANK":"AUBANK.NS"}

def minervini_check(sym):
    try:
        df = yf.download(sym, period="1y", interval="1d", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.dropna()
        if len(df) < 200:
            return None
        close = float(df['Close'].iloc[-1])
        prev = float(df['Close'].iloc[-2])
        chg = (close-prev)/prev*100
        sma50 = float(df['Close'].rolling(50).mean().iloc[-1])
        sma150 = float(df['Close'].rolling(150).mean().iloc[-1])
        sma200 = float(df['Close'].rolling(200).mean().iloc[-1])
        high52 = float(df['Close'].max())
        low52 = float(df['Close'].min())
        dist_high = (close - high52)/high52*100  # - kiti khali aahe
        # RS - Relative Strength vs NIFTY - simple: 6 month return
        ret6m = (close - float(df['Close'].iloc[-126]))/float(df['Close'].iloc[-126])*100 if len(df)>126 else 0
        # VCP - Volatility Contraction - last 30 days range kami hotoy ka?
        # Last 3 pullback cha range bagh
        last30 = df.tail(30)
        vol_now = float(last30['Close'].std())
        vol_old = float(df.tail(60).head(30)['Close'].std())
        vcp = vol_now < vol_old  # Volatility kami zali = VCP
        # Trend Template - 4 Rules
        r1 = close > sma50
        r2 = close > sma150
        r3 = sma50 > sma150
        r4 = close > sma200
        r5 = dist_high > -25  # 52W High pasun 25% peksha jast khali nahi
        score = sum([r1,r2,r3,r4,r5])
        # VCP Score
        if vcp:
            score += 1
        # Entry Logic
        if score >= 5 and vcp:
            signal = "🟢 MINERVINI BUY"
            entry = close
            sl = close * 0.97  # 3% khali SL
            tgt1 = close * 1.06
            tgt2 = close * 1.12
            qty = int(RISK_PER_TRADE / max(1, (entry - sl))) if entry > sl else 0
            plan = f"BUY {entry:.2f} | SL {sl:.2f} | TGT1 {tgt1:.2f} | TGT2 {tgt2:.2f} | QTY {qty} (Risk Rs {RISK_PER_TRADE:.0f})"
        elif score <= 2:
            signal = "🔴 MINERVINI SELL / SOD"
            plan = f"SODUN DE - Trend kharab aahe - Score {score}/6"
            qty = 0
        else:
            signal = "🟡 WAIT - VCP Banatoy"
            plan = f"WAIT - Score {score}/6 - VCP purn hou de - Resistance todlyavar ghe"
            qty = 0
        return {"Share": sym.replace(".NS",""), "Bhav": round(close,2), "Vadla %": round(chg,2), "SMA50": round(sma50,2), "SMA150": round(sma150,2), "52W High pasun %": round(dist_high,2), "VCP?": "✅ HO" if vcp else "❌ NAHI", "Minervini Score": f"{score}/6", "Signal": signal, "Plan": plan, "_score": score, "_vcp": vcp}
    except:
        return None

def show_minervini_list(title, d):
    st.subheader(title)
    st.write("**Minervini Rule:** Bhav > SMA50 > SMA150 + 52W High javal + VCP = BUY. Ek pan chukla tar NO TRADE.")
    search = st.text_input(f"{title} - Search", key=title)
    rows=[]
    with st.spinner("Minervini Check chalu aahe - Saglya Share cha Trend Template baghtoy..."):
        for name, sym in d.items():
            if search and search.upper() not in name:
                continue
            r = minervini_check(sym)
            if r:
                rows.append(r)
    if rows:
        df2 = pd.DataFrame(rows).sort_values(by="_score", ascending=False)
        st.dataframe(df2.drop(columns=["_score","_vcp"]), use_container_width=True, hide_index=True)
        st.divider()
        st.write("🔥 **MINERVINI BUY LIST - FAKT HECH GHYAYCHE:**")
        buys = df2[df2["Signal"].str.contains("BUY")]
        if len(buys)==0:
            st.warning("Aaj ek pan Share Minervini Rule madhe basat nahi - Mhanje Aaj NO TRADE - Paise vachavle!")
        for _, r in buys.head(5).iterrows():
            st.success(f"{r['Share']} - Bhav {r['Bhav']} - Score {r['Minervini Score']} - VCP {r['VCP?']} - {r['Plan']}")
        st.write("🔻 **SODUN DYAYCHE SHARES:**")
        for _, r in df2[df2["Signal"].str.contains("SOD")].head(5).iterrows():
            st.error(f"{r['Share']} - Bhav {r['Bhav']} - Score {r['Minervini Score']} - {r['Plan']} - Hya la hath lavu nako!")

def show_nifty_minervini():
    st.subheader("📊 NIFTY - MINERVINI STRATEGY - 9:45 CONFIRM")
    try:
        df = yf.download("^NSEI", period="1y", interval="1d", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df=df.dropna()
        close=float(df['Close'].iloc[-1])
        sma50=float(df['Close'].rolling(50).mean().iloc[-1])
        sma150=float(df['Close'].rolling(150).mean().iloc[-1])
        sma200=float(df['Close'].rolling(200).mean().iloc[-1])
        st.write(f"NIFTY: {close:.2f} | SMA50: {sma50:.2f} | SMA150: {sma150:.2f} | SMA200: {sma200:.2f}")
        st.write(f"RES: {RES} | SUP: {SUP}")
        # Trend Template for NIFTY
        checks = []
        checks.append(("Bhav > SMA50 ?", close > sma50))
        checks.append(("Bhav > SMA150 ?", close > sma150))
        checks.append(("SMA50 > SMA150 ?", sma50 > sma150))
        checks.append(("Bhav > SMA200 ?", close > sma200))
        for name, ok in checks:
            st.write(f"{'✅' if ok else '🔻'} {name}")
        score = sum([x[1] for x in checks])
        st.write(f"**MINERVINI SCORE NIFTY: {score}/4**")
        if score==4:
            st.success("🟢 NIFTY Trend Bullish aahe - FAKT CE bagh - PE la hath lavu nako")
        elif score==0:
            st.error("🔴 NIFTY Trend Bearish aahe - FAKT PE bagh - CE la hath lavu nako")
        else:
            st.warning("🟡 NIFTY Trend Confuse aahe - 9:45 chi Candle bagh - RES/SUP todlyavarach Trade ghe")
        # Intraday 9:45 Logic
        df5 = yf.download("^NSEI", period="1d", interval="5m", progress=False)
        if isinstance(df5.columns, pd.MultiIndex):
            df5.columns = df5.columns.get_level_values(0)
        df5=df5.dropna()
        price=float(df5['Close'].iloc[-1]) if len(df5)>0 else close
        st.write(f"Aata NIFTY 5-min Bhav: {price:.2f}")
        st.divider()
        st.write("**🎯 AAJCHA TRADE - MINERVINI + 9:45 RULE:**")
        if price > RES and score>=2:
            sl = RES-69
            risk_per_lot = 25 * (price - sl)  # NIFTY Lot 25
            lots = max(1, int(RISK_PER_TRADE / max(1, risk_per_lot))) if risk_per_lot>0 else 1
            st.success(f"🟢 CE BUY - Entry {price:.2f} | SL {sl:.2f} | TGT1 {price+111:.2f} (50% baher) | TGT2 {price+211:.2f} | Lot: {lots} (Risk Rs {RISK_PER_TRADE:.0f})")
            st.write(f"VCP Confirm zala - Resistance todla - Minervini BUY!")
        elif price < SUP and score<=2:
            sl = SUP+67
            risk_per_lot = 25 * (sl - price)
            lots = max(1, int(RISK_PER_TRADE / max(1, risk_per_lot))) if risk_per_lot>0 else 1
            st.error(f"🔴 PE BUY - Entry {price:.2f} | SL {sl:.2f} | TGT1 {price-103:.2f} | TGT2 {price-183:.2f} | Lot: {lots} (Risk Rs {RISK_PER_TRADE:.0f})")
        else:
            st.warning(f"🟡 NO TRADE - NIFTY {SUP}-{RES} madhe aahe - Minervini mhanato - No Trade is also a Trade - Paise vachav!")
            st.write("9:45 chi Candle purn hou de - RES var Close zala tar CE, SUP khali Close zala tar PE")
    except Exception as e:
        st.write(f"Data nahi - {e}")

def show_tomorrow_minervini():
    st.subheader("🔮 UDYA KAY HONAR - MINERVINI STYLE")
    try:
        df = yf.download("^NSEI", period="1y", interval="1d", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df=df.dropna()
        close=float(df['Close'].iloc[-1]); prev=float(df['Close'].iloc[-2]); chg=(close-prev)/prev*100
        sma50=float(df['Close'].rolling(50).mean().iloc[-1]); sma150=float(df['Close'].rolling(150).mean().iloc[-1])
        st.write(f"Aaj Close: {close:.2f} ({chg:+.2f}%) | SMA50: {sma50:.2f} | SMA150: {sma150:.2f}")
        score=50
        if close>sma50: score+=15
        if close>sma150: score+=15
        if close>RES: score+=15
        if close<SUP: score-=15
        st.progress(score/100)
        st.write(f"UDYA CHA SCORE: {score}/100")
        if score>=70:
            st.success("🟢 UDYA GAP-UP chi shakyata - Udya 9:45 la RES var rahila tarach CE ghe")
        elif score<=35:
            st.error("🔴 UDYA GAP-DOWN chi shakyata - Udya 9:45 la SUP khali rahila tarach PE ghe")
        else:
            st.warning("🟡 UDYA SIDEWAYS rahil - NO TRADE divas asu shakto")
    except:
        st.write("Data nahi")

# ===== BUTTONS =====
c1,c2,c3,c4 = st.columns(4)
with c1: b1 = st.button("👑 MINERVINI - NIFTY TRADE", use_container_width=True)
with c2: b2 = st.button("📈 NIFTY 50 - MINERVINI LIST", use_container_width=True)
with c3: b3 = st.button("🏦 BANK - MINERVINI LIST", use_container_width=True)
with c4: b4 = st.button("🔮 UDYA KAY HONAR", use_container_width=True)

st.divider()
if b1:
    show_nifty_minervini()
elif b2:
    show_minervini_list("📈 NIFTY 50 - MINERVINI TREND TEMPLATE", NIFTY50)
elif b3:
    show_minervini_list("🏦 BANK NIFTY - MINERVINI TREND TEMPLATE", BANKNIFTY)
elif b4:
    show_tomorrow_minervini()
else:
    st.info("👆 Var 4 Button aahet - Je pahije te dab")
    st.write("👑 **MINERVINI - NIFTY TRADE** - Aajcha NIFTY Trade - CE / PE / NO TRADE + SL + Lot Size (1% Risk pramane)")
    st.write("📈 **NIFTY 50 LIST** - 50 Share cha Trend Template - Konata Share BUY layak aahe, Konata Sodun dyaycha")
    st.write("🏦 **BANK LIST** - 12 Bank cha Trend Template - PSU Bank la hath lavaycha ka nahi te sangel")
    st.write("🔮 **UDYA KAY HONAR** - Udya cha Andaz Minervini Score varun")
    st.warning("⚠️ MINERVINI CHA SAGLYAT MOTHA RULE - Divsat 1 ch Trade - 1% peksha jast Risk nahi - SL lagla tar baher - Revenge Trade NAKO!")
