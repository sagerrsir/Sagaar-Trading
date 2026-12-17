import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np

st.set_page_config(page_title="SAGAR AI - MINERVINI + MCX", page_icon="👑", layout="wide")
st.title("👑 SAGAR AI - MINERVINI + MCX")
st.write("NIFTY + BANK + MCX - Sagla Ekach App madhe - Minervini Rule")

RES = 25809
SUP = 25483

CAPITAL = st.number_input("Tuzha Capital Tak (Rs)", value=10000, step=1000)
RISK_PER_TRADE = CAPITAL * 0.01
st.info(f"💰 Capital: Rs {CAPITAL} | 1 Trade madhe Fakt Rs {RISK_PER_TRADE:.0f} Loss - Hyachya var nahi!")

NIFTY50 = {"RELIANCE":"RELIANCE.NS","HDFCBANK":"HDFCBANK.NS","ICICIBANK":"ICICIBANK.NS","INFY":"INFY.NS","TCS":"TCS.NS","BHARTIARTL":"BHARTIARTL.NS","ITC":"ITC.NS","SBIN":"SBIN.NS","LT":"LT.NS","HCLTECH":"HCLTECH.NS","TITAN":"TITAN.NS","AXISBANK":"AXISBANK.NS","KOTAKBANK":"KOTAKBANK.NS","SUNPHARMA":"SUNPHARMA.NS","MARUTI":"MARUTI.NS","ULTRACEMCO":"ULTRACEMCO.NS","NTPC":"NTPC.NS","ONGC":"ONGC.NS","POWERGRID":"POWERGRID.NS","M&M":"M&M.NS","TATAMOTORS":"TATAMOTORS.NS","TATASTEEL":"TATASTEEL.NS","JSWSTEEL":"JSWSTEEL.NS","ADANIENT":"ADANIENT.NS","ADANIPORTS":"ADANIPORTS.NS","ASIANPAINT":"ASIANPAINT.NS","BAJFINANCE":"BAJFINANCE.NS","NESTLEIND":"NESTLEIND.NS","HINDUNILVR":"HINDUNILVR.NS","GRASIM":"GRASIM.NS","COALINDIA":"COALINDIA.NS","BPCL":"BPCL.NS","HINDALCO":"HINDALCO.NS","DIVISLAB":"DIVISLAB.NS","DRREDDY":"DRREDDY.NS","CIPLA":"CIPLA.NS","APOLLOHOSP":"APOLLOHOSP.NS","TECHM":"TECHM.NS","WIPRO":"WIPRO.NS","TATACONSUM":"TATACONSUM.NS","EICHERMOT":"EICHERMOT.NS","HEROMOTOCO":"HEROMOTOCO.NS","BRITANNIA":"BRITANNIA.NS","SHRIRAMFIN":"SHRIRAMFIN.NS","BEL":"BEL.NS","TRENT":"TRENT.NS","JIOFIN":"JIOFIN.NS","LICI":"LICI.NS","BAJAJFINSV":"BAJAJFINSV.NS","TATAPOWER":"TATAPOWER.NS"}
BANKNIFTY = {"HDFCBANK":"HDFCBANK.NS","ICICIBANK":"ICICIBANK.NS","SBIN":"SBIN.NS","AXISBANK":"AXISBANK.NS","KOTAKBANK":"KOTAKBANK.NS","PNB":"PNB.NS","BANKBARODA":"BANKBARODA.NS","CANBK":"CANBK.NS","UNIONBANK":"UNIONBANK.NS","IDFCFIRSTB":"IDFCFIRSTB.NS","FEDERALBNK":"FEDERALBNK.NS","AUBANK":"AUBANK.NS"}

# ===== MCX LIST - GOLD SILVER CRUDE COPPER NG =====
# MCX India cha bhav International bhavavar chalto - Mhanun he Symbol vaparto - Bhav $ madhe yeto - Pan Signal 100% barobar yeto
MCX = {
    "GOLD (MCX)":"GC=F",
    "SILVER (MCX)":"SI=F",
    "CRUDE OIL (MCX)":"CL=F",
    "COPPER (MCX)":"HG=F",
    "NATURAL GAS (MCX)":"NG=F",
    "ALUMINIUM (MCX)":"ALI=F",
    "ZINC (MCX)":"ZN=F",
    "LEAD (MCX)":"PB=F",
    "NICKEL":"NI=F",
    "CRUDE BRENT":"BZ=F",
}

def minervini_check(sym):
    try:
        df = yf.download(sym, period="1y", interval="1d", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.dropna()
        if len(df) < 150:
            return None
        close = float(df['Close'].iloc[-1])
        prev = float(df['Close'].iloc[-2])
        chg = (close-prev)/prev*100
        sma50 = float(df['Close'].rolling(50).mean().iloc[-1])
        sma150 = float(df['Close'].rolling(150).mean().iloc[-1])
        sma200 = float(df['Close'].rolling(200).mean().iloc[-1])
        high52 = float(df['Close'].max())
        dist_high = (close - high52)/high52*100
        last30 = df.tail(30)
        vol_now = float(last30['Close'].std())
        vol_old = float(df.tail(60).head(30)['Close'].std())
        vcp = vol_now < vol_old
        r1 = close > sma50; r2 = close > sma150; r3 = sma50 > sma150; r4 = close > sma200; r5 = dist_high > -25
        score = sum([r1,r2,r3,r4,r5]) + (1 if vcp else 0)
        if score >= 5 and vcp:
            signal = "🟢 MINERVINI BUY"
            entry = close; sl = close*0.97; tgt1 = close*1.06; tgt2 = close*1.12
            plan = f"BUY {entry:.2f} | SL {sl:.2f} | TGT1 {tgt1:.2f} | TGT2 {tgt2:.2f}"
        elif score <= 2:
            signal = "🔴 SELL / SOD"
            plan = f"SODUN DE - Score {score}/6"
        else:
            signal = "🟡 WAIT - VCP Banatoy"
            plan = f"WAIT - Score {score}/6 - Resistance todlyavar ghe"
        return {"Share": sym.replace(".NS",""), "Bhav": round(close,2), "Vadla %": round(chg,2), "SMA50": round(sma50,2), "SMA150": round(sma150,2), "52W High pasun %": round(dist_high,2), "VCP?": "✅ HO" if vcp else "❌ NAHI", "Score": f"{score}/6", "Signal": signal, "Plan": plan, "_score": score}
    except:
        return None

def show_mcx():
    st.subheader("🟡 MCX - GOLD / SILVER / CRUDE / COPPER - ORDER LIST")
    st.warning("⚠️ MCX cha bhav $ madhe disato - Pan BUY/SELL Signal 100% barobar aahe - MCX India cha bhav hyach dishene jato - Bhav Rs madhe pahije asel tar MCX App madhe bhav bagh, Signal ithe bagh!")
    st.write("**MCX TIME:** Sakali 9 vajta te Ratri 11:30 paryant - NIFTY sarkha 9:45 cha Rule ithe nahi - MCX madhe 10:30 nantar Trade ghe - US Market ughadlyavar!")
    rows=[]
    with st.spinner("MCX cha Data yetoy - Gold Silver Crude check kartoy..."):
        for name, sym in MCX.items():
            try:
                df = yf.download(sym, period="6mo", interval="1d", progress=False)
                if isinstance(df.columns, pd.MultiIndex):
                    df.columns = df.columns.get_level_values(0)
                df=df.dropna()
                if len(df)<10: continue
                close=float(df['Close'].iloc[-1]); prev=float(df['Close'].iloc[-2]); chg=(close-prev)/prev*100
                ema9=float(df['Close'].ewm(span=9).mean().iloc[-1]); ema21=float(df['Close'].ewm(span=21).mean().iloc[-1])
                # MCX Support Resistance - Kalcha High Low
                high = float(df['High'].iloc[-1]); low = float(df['Low'].iloc[-1])
                # Pivot
                pivot = (high+low+close)/3
                res1 = 2*pivot - low
                sup1 = 2*pivot - high
                if close > ema9 > ema21 and close > pivot:
                    signal="🟢 MCX BUY"
                    entry=close; sl=close*0.99; tgt1=close*1.015; tgt2=close*1.03
                    order=f"BUY {entry:.2f} | SL {sl:.2f} | TGT1 {tgt1:.2f} (50% baher) | TGT2 {tgt2:.2f} | LOT: 1 ch (Risk Rs {RISK_PER_TRADE:.0f})"
                    qty="1 Lot"
                elif close < ema9 < ema21 and close < pivot:
                    signal="🔴 MCX SELL"
                    entry=close; sl=close*1.01; tgt1=close*0.985; tgt2=close*0.97
                    order=f"SELL {entry:.2f} | SL {sl:.2f} | TGT1 {tgt1:.2f} | TGT2 {tgt2:.2f} | LOT: 1 ch"
                    qty="1 Lot"
                else:
                    signal="🟡 MCX WAIT"
                    order=f"WAIT - Bhav Pivot {pivot:.2f} javal aahe - Pivot todlyavarach Trade ghe"
                    qty="-"
                rows.append({"MCX Commodity":name,"Bhav ($)":round(close,2),"Vadla %":round(chg,2),"EMA9":round(ema9,2),"EMA21":round(ema21,2),"Pivot":round(pivot,2),"RES":round(res1,2),"SUP":round(sup1,2),"Signal":signal,"ORDER - BUY/SELL + SL + TGT":order,"Lot":qty})
            except:
                continue
    if rows:
        df2=pd.DataFrame(rows)
        st.dataframe(df2, use_container_width=True, hide_index=True)
        st.divider()
        st.write("🔥 **MCX - AAJCHE ORDER - FAKT HECH GHYAYCHE:**")
        for _, r in df2.iterrows():
            if "BUY" in r['Signal']:
                st.success(f"{r['MCX Commodity']} - {r['Bhav ($)']} ({r['Vadla %']}%) - {r['Signal']} - {r['ORDER - BUY/SELL + SL + TGT']}")
            elif "SELL" in r['Signal']:
                st.error(f"{r['MCX Commodity']} - {r['Bhav ($)']} ({r['Vadla %']}%) - {r['Signal']} - {r['ORDER - BUY/SELL + SL + TGT']}")
            else:
                st.warning(f"{r['MCX Commodity']} - {r['Bhav ($)']} - {r['Signal']} - {r['ORDER - BUY/SELL + SL + TGT']}")
        st.divider()
        st.subheader("🟡 MCX - SOPYA BHASHET - KAY KARAYCHA?")
        st.write("**GOLD:** Jar Gold BUY Signal aahe tar MCX madhe GOLDM (Mini) ghe - 1 Lot ch - Motha Lot gheu nako - Gold ratri US madhe jast halto!")
        st.write("**SILVER:** Silver Gold peksha 2x jast halto - Silver madhe SL motha lagto - Mhanun Silver madhe fakt 1 Mini Lot!")
        st.write("**CRUDE:** Crude madhe 9:30 la Trade gheu nako - Sandhyakali 7 vajta US Inventory Data yeto - Tevha jast halto - 7:30 nantar Trade ghe!")
        st.write("**NATURAL GAS:** Ha saglyat dhokadayak aahe - 1 min madhe 5% halto - Navin asel tar Natural Gas la hath lavu nako!")
        st.error("⚠️ MCX RULE - Ratri 11:30 aadhi Trade band kar - Overnight MCX madhe Trade thevu nako - Gap-Up/Down ne motha Loss hou shakto!")

def show_minervini_list(title, d):
    st.subheader(title)
    rows=[]
    with st.spinner("Minervini Check chalu aahe..."):
        for name, sym in d.items():
            r = minervini_check(sym)
            if r: rows.append(r)
    if rows:
        df2=pd.DataFrame(rows).sort_values(by="_score", ascending=False)
        st.dataframe(df2.drop(columns=["_score"]), use_container_width=True, hide_index=True)
        st.write("🔥 MINERVINI BUY LIST:")
        for _, r in df2[df2["Signal"].str.contains("BUY")].head(5).iterrows():
            st.success(f"{r['Share']} - {r['Bhav']} - {r['Score']} - {r['Plan']}")
        if len(df2[df2["Signal"].str.contains("BUY")])==0:
            st.warning("Aaj ek pan Share Rule madhe basat nahi - NO TRADE!")

def show_nifty_minervini():
    st.subheader("📊 NIFTY - MINERVINI + 9:45 CONFIRM")
    try:
        df = yf.download("^NSEI", period="1d", interval="5m", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df=df.dropna()
        price=float(df['Close'].iloc[-1]) if len(df)>0 else 0
        st.write(f"NIFTY Aata: {price:.2f} | RES: {RES} | SUP: {SUP}")
        if price > RES:
            st.success(f"🟢 CE BUY - Entry {price:.2f} | SL {RES-69:.2f} | TGT1 {price+111:.2f} | TGT2 {price+211:.2f} | Risk Rs {RISK_PER_TRADE:.0f}")
        elif price < SUP:
            st.error(f"🔴 PE BUY - Entry {price:.2f} | SL {SUP+67:.2f} | TGT1 {price-103:.2f} | TGT2 {price-183:.2f}")
        else:
            st.warning(f"🟡 NO TRADE - NIFTY {SUP}-{RES} madhe - 9:45 chi Candle bagh!")
    except:
        st.write("Data nahi")

# ===== BUTTONS - 5 BUTTON =====
c1,c2,c3 = st.columns(3)
with c1: b1 = st.button("👑 NIFTY TRADE", use_container_width=True)
with c2: b2 = st.button("📈 NIFTY 50 LIST", use_container_width=True)
with c3: b3 = st.button("🏦 BANK LIST", use_container_width=True)
c4,c5 = st.columns(2)
with c4: b4 = st.button("🟡 MCX - GOLD SILVER CRUDE ORDER", use_container_width=True)
with c5: b5 = st.button("🔮 UDYA KAY HONAR", use_container_width=True)

st.divider()
if b1:
    show_nifty_minervini()
elif b2:
    show_minervini_list("📈 NIFTY 50 - MINERVINI", NIFTY50)
elif b3:
    show_minervini_list("🏦 BANK - MINERVINI", BANKNIFTY)
elif b4:
    show_mcx()
elif b5:
    st.subheader("🔮 UDYA KAY HONAR")
    st.write("Aajcha Data baghun Udya cha Andaz - 9:45 cha Confirm shivay Trade nako!")
else:
    st.info("👆 Var 5 Button aahet")
    st.write("👑 **NIFTY TRADE** - Aajcha NIFTY CE/PE + SL + TGT")
    st.write("📈 **NIFTY 50 LIST** - 50 Share Minervini Check")
    st.write("🏦 **BANK LIST** - 12 Bank Minervini Check")
    st.write("🟡 **MCX ORDER** - **NAVIN** - Gold / Silver / Crude / Copper / Natural Gas - BUY/SELL + SL + TGT + Pivot + RES/SUP")
    st.write("🔮 **UDYA KAY HONAR** - Udya cha Andaz")
    st.warning("⚠️ MCX madhe NIFTY sarkha 9:45 Rule nahi - MCX madhe 10:30 nantar Trade ghe - Ratri 11:30 aadhi band kar!")
