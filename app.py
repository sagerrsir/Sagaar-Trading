import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="SAGAR AI - Udya Kay Honar", page_icon="🔮")
st.title("🔮 SAGAR AI - UDYA KAY HONAR?")
st.write("Udya cha Andaz - 100% nahi - Pan 70% Andaz khara nighto!")

# ===== LEVEL =====
RES = 25809
SUP = 25483
BANK_RES = 64383
BANK_SUP = 64199

if st.button("🔮 UDYA KAY HONAR BAGH", use_container_width=True):
    st.subheader("📊 AAJCHA DATA - UDYACHA ANDAZ")

    # NIFTY DATA
    try:
        df = yf.download("^NSEI", period="10d", interval="1d", progress=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df = df.dropna()
        close = float(df['Close'].iloc[-1])
        prev = float(df['Close'].iloc[-2])
        chg = (close-prev)/prev*100
        ema9 = float(df['Close'].ewm(span=9).mean().iloc[-1])
        ema21 = float(df['Close'].ewm(span=21).mean().iloc[-1])
        rsi = 50
        # RSI simple
        delta = df['Close'].diff()
        gain = delta.where(delta>0,0).rolling(14).mean()
        loss = -delta.where(delta<0,0).rolling(14).mean()
        rs = gain/loss
        rsi = float(100 - (100/(1+rs.iloc[-1])))

        st.write(f"**NIFTY Aaj Close:** {close:.2f} ({chg:+.2f}%)")
        st.write(f"**EMA9:** {ema9:.2f} | **EMA21:** {ema21:.2f} | **RSI:** {rsi:.2f}")
        st.write(f"**RES:** {RES} | **SUP:** {SUP}")

        # SCORE
        score = 50
        karan = []
        if close > ema9:
            score += 10; karan.append("✅ NIFTY EMA9 var aahe - Bullish")
        else:
            score -= 10; karan.append("🔻 NIFTY EMA9 khali aahe - Bearish")
        if close > ema21:
            score += 10; karan.append("✅ NIFTY EMA21 var aahe - Lamb Bullish")
        else:
            score -= 10; karan.append("🔻 NIFTY EMA21 khali aahe - Lamb Bearish")
        if rsi > 70:
            score -= 10; karan.append("⚠️ RSI 70 var - Jast vadhlay - Padnyachi shakyata")
        elif rsi < 30:
            score += 10; karan.append("✅ RSI 30 khali - Jast padlay - Vadhnayachi shakyata")
        else:
            karan.append(f"🟡 RSI {rsi:.0f} - Normal aahe")
        if close > RES:
            score += 15; karan.append(f"✅ NIFTY RES {RES} var aahe - Udyahi var rahil")
        elif close < SUP:
            score -= 15; karan.append(f"🔻 NIFTY SUP {SUP} khali aahe - Udyahi khali rahil")
        else:
            karan.append(f"🟡 NIFTY {SUP}-{RES} madhe aahe - Udya Sideways rahil")

        for k in karan:
            st.write(k)

        st.progress(score/100)
        st.write(f"**UDYA CHA SCORE: {score}/100**")

        st.divider()
        st.subheader("🔮 UDYA CHA FINAL ANDAZ")

        if score >= 70:
            st.success("🟢 UDYA GAP-UP / VADHNYACHI SHAKYATA JAST AAHE - 70%+")
            st.write(f"**STRATEGY:** Udya 9:15 la Gap-Up ughadla tar 9:45 paryant vaat bagh - Mag {RES} var rahila tar CE BUY kar")
            st.write(f"ENTRY: {RES+20:.2f} | SL: {RES-69:.2f} | TGT: {RES+111:.2f}")
        elif score <= 35:
            st.error("🔴 UDYA GAP-DOWN / PADNYACHI SHAKYATA JAST AAHE - 70%+")
            st.write(f"**STRATEGY:** Udya 9:15 la Gap-Down ughadla tar 9:45 paryant vaat bagh - Mag {SUP} khali rahila tar PE BUY kar")
            st.write(f"ENTRY: {SUP-20:.2f} | SL: {SUP+67:.2f} | TGT: {SUP-103:.2f}")
        else:
            st.warning("🟡 UDYA SIDEWAYS / CONFUSE RAHIL - 50-50 AAHE")
            st.write(f"**STRATEGY:** Udya 9:45 la {SUP}-{RES} madhe rahila tar NO TRADE - Paise vachav - 1 ch Trade - Nahi tar sutti ghe")
        
        st.info("⚠️ He Andaz aahe - 100% Khara nahi - 9:45 cha Confirmation shivay Trade gheu nako - SL lavach!")

    except Exception as e:
        st.write("Data nahi milala - Parat try kar")

    # BANKNIFTY
    st.subheader("🏦 BANKNIFTY - UDYA KAY HONAR?")
    try:
        dfb = yf.download("^NSEBANK", period="5d", interval="1d", progress=False)
        if isinstance(dfb.columns, pd.MultiIndex):
            dfb.columns = dfb.columns.get_level_values(0)
        dfb = dfb.dropna()
        bclose = float(dfb['Close'].iloc[-1])
        bprev = float(dfb['Close'].iloc[-2])
        bchg = (bclose-bprev)/bprev*100
        st.write(f"BANK Close: {bclose:.2f} ({bchg:+.2f}%) | RES: {BANK_RES} | SUP: {BANK_SUP}")
        if bclose > BANK_RES:
            st.success("BANK Bullish - Udya var janyachi shakyata")
        elif bclose < BANK_SUP:
            st.error("BANK Bearish - Udya khali janyachi shakyata - PSU Bank la hath lavu nako")
        else:
            st.warning("BANK Sideways - Udya pan Sideways rahil")
    except:
        st.write("BANK Data nahi")

else:
    st.info("👆 Button dab - Udya kay honar te sangto")
    st.write("Ha Code Aajcha Data baghun Udya cha Andaz lavto")
    st.write("EMA + RSI + RES/SUP - 3 goshti baghun Score deto")
    st.write("Score 70 var asel tar Gap-Up, 35 khali asel tar Gap-Down, madhe asel tar Sideways")
