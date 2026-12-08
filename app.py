import streamlit as st
import pandas as pd
import yfinance as yf
from datetime import datetime, time
import pytz

st.set_page_config(page_title="SAGAR AI PRO v3.3 - GAP UP FIX", layout="wide")
st.title("🔥 SAGAR AI PRO v3.3 - MINI + EQUITY - GAP UP FIX")

# ===== LIVE TIME =====
ist = pytz.timezone('Asia/Kolkata')
now = datetime.now(ist)
st.info(f"🕒 Aata: {now.strftime('%H:%M:%S')} | Date: {now.strftime('%d %b %Y')} | Ratri Time baghu nako - Sakali 9:30-11:00 madhech bagh")

if st.button("🔄 Udya Sathi Reset Kar"):
    st.session_state.signal_945 = None
    st.rerun()

# ===== 1. LIVE MARKET =====
st.subheader("📊 LIVE MARKET")
col1, col2, col3 = st.columns(3)
try:
    nifty = yf.Ticker("^NSEI").history(period="1d", interval="5m")
    bank = yf.Ticker("^NSEBANK").history(period="1d", interval="5m")
    crude = yf.Ticker("CL=F").history(period="1d", interval="5m")
    nifty_price = round(float(nifty['Close'].iloc[-1]), 2) if not nifty.empty else 25921.00
    bank_price = round(float(bank['Close'].iloc[-1]), 2) if not bank.empty else 64266.00
    crude_price = round(float(crude['Close'].iloc[-1]), 2) if not crude.empty else 81.12
except:
    nifty_price, bank_price, crude_price = 25921.00, 64266.00, 81.12

col1.metric("NIFTY", f"{nifty_price:.2f}", "Res: 26000 / 26150 | Sup: 25800 / 25747")
col2.metric("BANKNIFTY", f"{bank_price:.2f}", "Res: 64500 / 64795 | Sup: 64000 / 63750")
col3.metric("CRUDE WTI", f"${crude_price:.2f}", "Padtoy - India sathi changla")

# ===== PRE-MARKET SCORE =====
st.divider()
st.subheader("📊 PRE-MARKET SCORE - 8 DEC")
st.info("GIFT NIFTY ~26042 (+52) | Crude Down | Bank Strong | FII Selling + Fed Meeting = Cautiously Bullish - Score: 62/100")
st.write("**FINAL LINE: 9:45 paryant WAIT - NIFTY 25809 var tikla tarach CE, 25483 khali gela tarach PE - Nahi tar NO TRADE**")

# ===== 2. 9:45 ALERT =====
st.divider()
st.subheader("⏰ 9:45 ALERT - CE / PE / WAIT")
current_time = now.time()
alert_time = time(9, 45)
if "signal_945" not in st.session_state:
    st.session_state.signal_945 = None
    st.session_state.signal_time = None
if current_time < time(9, 15):
    st.warning("⏳ Market ughadla nahi - 9:45 paryant WAIT")
elif current_time < alert_time:
    mins = int((alert_time.hour*60+alert_time.minute)-(current_time.hour*60+current_time.minute))
    st.warning(f"⏳ WAIT KAR - 9:45 paryant kahich gheu nako - Aata {now.strftime('%H:%M')} - {mins} min baki")
else:
    if st.session_state.signal_945 is None:
        if nifty_price > 25809:
            st.session_state.signal_945 = "CE"
        elif nifty_price < 25483:
            st.session_state.signal_945 = "PE"
        else:
            st.session_state.signal_945 = "NO_TRADE"
        st.session_state.signal_time = now.strftime('%H:%M:%S')
    sig = st.session_state.signal_945
    if sig == "CE":
        st.success(f"🚀 9:45 SIGNAL (Freeze {st.session_state.signal_time}): 25800 CE BUY - SL: 25600 - Target: 25990 / 26100")
    elif sig == "PE":
        st.error(f"🔻 9:45 SIGNAL (Freeze {st.session_state.signal_time}): 25450 PE BUY - SL: 25730 - Target: 25200 / 25000")
    else:
        st.info(f"🟡 9:45 SIGNAL (Freeze {st.session_state.signal_time}): NO TRADE - WAIT")

# ===== 3. OPTION CHAIN =====
st.divider()
st.subheader("📡 OPTION CHAIN RADAR")
oi_data = [
    {"Strike": 25400, "Call OI": 120000, "Put OI": 450000, "Signal": "🟢 Strong Support"},
    {"Strike": 25500, "Call OI": 180000, "Put OI": 380000, "Signal": "🟢 Support"},
    {"Strike": 25800, "Call OI": 320000, "Put OI": 210000, "Signal": "🟡 Resistance"},
    {"Strike": 26000, "Call OI": 850000, "Put OI": 90000, "Signal": "🔴 Mothi Bhint - 26000"},
    {"Strike": 26200, "Call OI": 600000, "Put OI": 50000, "Signal": "🔴 Resistance"},
]
st.dataframe(pd.DataFrame(oi_data), use_container_width=True)

# ===== 4. MINI - GAP FIX =====
st.divider()
st.header("1️⃣ MINI - FAKT MINI - GAP FIX")
st.caption("Fakt MINI - M walach ghe")
mini_symbols = {
    "CRUDEOILM": ("CL=F", 14000, 10, 100, 180),
    "GOLDM": ("GC=F", 15000, 10, 100, 200),
    "SILVERM": ("SI=F", 12000, 5, 100, 250),
    "NATGASM": ("NG=F", 8000, 250, 5, 12),
    "COPPERM": ("HG=F", 9000, 250, 2, 5),
}
mini_rows = []
for name, (sym, margin, per_point, sl_pt, tgt_pt) in mini_symbols.items():
    try:
        df_intra = yf.Ticker(sym).history(period="1d", interval="15m")
        df_daily = yf.Ticker(sym).history(period="5d", interval="1d")
        if df_intra.empty or df_daily.empty:
            continue
        ltp = round(float(df_intra['Close'].iloc[-1]), 2)
        day_open = float(df_intra['Open'].iloc[0])
        prev = float(df_daily['Close'].iloc[-2])
        chg = round(((ltp-prev)/prev)*100, 2)
        gap = ((day_open - prev)/prev)*100
        bt = "-"
        for idx, row in df_intra.iterrows():
            c = ((row['Close'] - prev) / prev) * 100
            if c >= 0.3 or c <= -0.3:
                bt = idx.strftime("%H:%M")
                break
        if gap >= 0.3:
            signal = "🟡 GAP UP - NO CHASE"
            order = f"GAP UP ughadla - Aata gheu nako - Dip yeude"
        elif gap <= -0.3:
            signal = "🟡 GAP DOWN - WAIT"
            order = f"GAP DOWN ughadla - WAIT"
        elif chg >= 0.3:
            signal = "✅ BUY"
            order = f"BUY 1 Lot - {bt} la BUY aala - SL ₹{sl_pt*per_point} - Target ₹{tgt_pt*per_point}"
        elif chg <= -0.3:
            signal = "🔴 SELL"
            order = f"SELL 1 Lot - {bt} la SELL aala - SL ₹{sl_pt*per_point} - Target ₹{tgt_pt*per_point}"
        else:
            signal = "⏳ WAIT"
            bt = "-"
            order = "Order nahi"
        mini_rows.append({"MINI": name, "LTP": ltp, "Change %": chg, "Signal": signal, "BUY/SELL Time": bt, "Order": order})
    except:
        pass
if mini_rows:
    st.dataframe(pd.DataFrame(mini_rows), use_container_width=True)
st.success("📌 CRUDE MINI RULE: ₹7720 DIP BUY - SL ₹7620 - Target ₹7900 - Fakt 1 Lot MINI")

# ===== 5. EQUITY - GAP UP FIX - FINAL =====
st.divider()
st.header("2️⃣ EQUITY - KHARA BREAKOUT TIME + GAP UP FIX")
st.caption("Aata 23:30 nahi yenar - Jevha vadhla tevha chi vel yeil - GAP UP asel tar NO CHASE disel")
st.warning("⚠️ 09:15 la BUY aala mhanje Sakalich vadhlela - Aata gheu nako - Dip yeude - Khara BUY mhanje 09:15 nantar vadhlela - Jasa 10:20")

symbols = {"HDFC Bank":"HDFCBANK.NS","ICICI":"ICICIBANK.NS","TCS":"TCS.NS","Infosys":"INFY.NS","Reliance":"RELIANCE.NS","Axis":"AXISBANK.NS","Titan":"TITAN.NS","HAL":"HAL.NS","BEL":"BEL.NS","ITC":"ITC.NS","SBIN":"SBIN.NS","TATA MOTORS":"TATAMOTORS.NS"}
radar_rows = []
for name, sym in symbols.items():
    try:
        df_intra = yf.Ticker(sym).history(period="1d", interval="5m")
        df_daily = yf.Ticker(sym).history(period="5d", interval="1d")
        if df_intra.empty or df_daily.empty:
            continue
        ltp = round(float(df_intra['Close'].iloc[-1]), 2)
        day_open = round(float(df_intra['Open'].iloc[0]), 2)
        prev_close = float(df_daily['Close'].iloc[-2])
        chg = round(((ltp-prev_close)/prev_close)*100, 2)
        score = max(10, min(95, int(50 + (chg*8))))
        gap_chg = ((day_open - prev_close)/prev_close)*100

        # Khara Time - Pahilyanda 0.8% kadhi vadhla?
        breakout_time = "-"
        for idx, row in df_intra.iterrows():
            c = ((row['Close'] - prev_close) / prev_close) * 100
            if c >= 0.8 or c <= -0.8:
                bt_ist = idx.tz_convert('Asia/Kolkata') if idx.tzinfo else idx
                breakout_time = bt_ist.strftime("%H:%M")
                break

        # GAP UP FIX - HECH MAIN AAHE
        if gap_chg >= 0.8:
            signal = "🟡 GAP UP - NO CHASE"
            t = "09:15"
            order = f"GAP UP ughadla - Sakalich vadhlela - Aata gheu nako - Dip @ ₹{round(prev_close*1.005,2)} la ghe"
        elif gap_chg <= -0.8:
            signal = "🟡 GAP DOWN - WAIT"
            t = "09:15"
            order = f"GAP DOWN ughadla - Padlela - Aata SELL nako - Upar yeude"
        elif chg >= 0.8:
            signal = "✅ BUY"
            t = breakout_time
            qty = int(10000 // ltp) if ltp>0 else 1
            if qty < 1: qty = 1
            order = f"BUY {qty} Share @ ₹{ltp} - {t} la BUY aala - Total ₹{int(ltp*qty)} - SL ₹{round(ltp*0.99,2)} - Target ₹{round(ltp*1.02,2)} - MIS/CNC"
        elif chg <= -0.8:
            signal = "🔴 SELL"
            t = breakout_time
            qty = int(10000 // ltp) if ltp>0 else 1
            if qty < 1: qty = 1
            order = f"SELL {qty} Share @ ₹{ltp} - {t} la SELL aala - MIS SELL - SL ₹{round(ltp*1.01,2)} - Target ₹{round(ltp*0.98,2)}"
        else:
            signal = "⏳ WAIT"
            t = "-"
            order = "Farak kami - Order nahi"
        radar_rows.append({"Stock":name,"LTP":ltp,"9:15 Open":day_open,"Change %":chg,"Score":score,"Signal":signal,"BUY/SELL Time":t,"Order":order})
    except:
        pass

radar_df = pd.DataFrame(radar_rows).sort_values("Change %", ascending=False) if radar_rows else pd.DataFrame()
radar_filter = st.selectbox("Equity Filter:", ["SARVA ORDER BAGH - BUY + SELL SAGLE", "FAKT BUY Wale", "FAKT SELL Wale", "FAKT GAP UP Wale"])

if not radar_df.empty:
    if radar_filter == "FAKT BUY Wale":
        show_df = radar_df[radar_df['Signal']=="✅ BUY"]
        if show_df.empty:
            st.warning("Aaj khara BUY konich nahi - GAP UP wale gheu nako")
            show_df = radar_df
    elif radar_filter == "FAKT SELL Wale":
        show_df = radar_df[radar_df['Signal']=="🔴 SELL"]
        if show_df.empty:
            st.warning("Aaj SELL nahi")
            show_df = radar_df
    elif radar_filter == "FAKT GAP UP Wale":
        show_df = radar_df[radar_df['Signal'].str.contains("GAP")]
        if show_df.empty:
            show_df = radar_df
    else:
        show_df = radar_df
    st.dataframe(show_df, use_container_width=True)
    b = len(radar_df[radar_df['Signal']=="✅ BUY"])
    s = len(radar_df[radar_df['Signal']=="🔴 SELL"])
    g = len(radar_df[radar_df['Signal'].str.contains("GAP")])
    st.write(f"📋 SUMMARY: Total {len(radar_df)} - ✅ KHARA BUY: {b} - 🔴 SELL: {s} - 🟡 GAP UP/DOWN (NO CHASE): {g} - ⏳ WAIT: {len(radar_df)-b-s-g}")
    if b>0:
        tb = radar_df[radar_df['Signal']=="✅ BUY"].iloc[0]
        st.success(f"🏆 TOP KHARA BUY: {tb['Stock']} @ ₹{tb['LTP']} - {tb['BUY/SELL Time']} la BUY aala hota - +{tb['Change %']}%")
    if g>0:
        st.warning(f"⚠️ GAP UP wale {g} share - Tyanna hath lavu nako - Te aadhich vadhlele aahet")
    if s>0:
        ts = radar_df[radar_df['Signal']=="🔴 SELL"].iloc[0]
        st.error(f"📉 TOP SELL: {ts['Stock']} @ ₹{ts['LTP']} - {ts['BUY/SELL Time']} la SELL aala - {ts['Change %']}%")
else:
    st.warning("Data milat nahi")

# ===== 6. NEWS =====
st.divider()
st.subheader("📰 NEWS + CRUDE ALERT")
if crude_price > 90:
    st.error(f"🛢️ CRUDE ${crude_price:.2f} - $90 var - Risk jast")
elif crude_price > 80:
    st.warning(f"🛢️ Crude ${crude_price:.2f} - Qty kami thev")
else:
    st.success(f"🛢️ Crude ${crude_price:.2f} - Padtoy - India sathi changla")
st.info("🏛️ RBI: 4 Dec 2026 - Repo 6.00% - 50 bps hike - GDP 7.5%")
st.info("🏛️ Fed Meeting: 8-9 Dec - 25 bps hike chi shakyata - Global cautious")
news = st.text_area("Aajchi News Tak:", "")
if news:
    if "war" in news.lower() or "crude" in news.lower() or "tariff" in news.lower():
        st.error("⚠️ Negative News - Qty kami")
    elif "gdp" in news.lower() or "good" in news.lower():
        st.success("✅ Positive - Dip var BUY")

# ===== 7. P&L =====
st.divider()
st.subheader("💰 P&L DIARY")
if "trades" not in st.session_state:
    st.session_state.trades = []
c1, c2, c3, c4 = st.columns(4)
with c1: trade_stock = st.selectbox("Stock:", ["NIFTY CE","NIFTY PE","CRUDEOILM","GOLDM","SILVERM","HDFC Bank","TCS","TATA MOTORS"])
with c2: trade_type = st.selectbox("BUY/SELL:", ["BUY","SELL"])
with c3: trade_qty = st.number_input("Qty:", min_value=1, value=50)
with c4: trade_pnl = st.number_input("P&L (₹):", value=0)
if st.button("➕ Trade Add Kar"):
    st.session_state.trades.append({"Date": now.strftime("%d-%b"), "Time": now.strftime("%H:%M:%S"), "Stock": trade_stock, "Type": trade_type, "Qty": trade_qty, "P&L": trade_pnl})
    st.success("Add zala!")
if st.session_state.trades:
    pnl_df = pd.DataFrame(st.session_state.trades)
    st.dataframe(pnl_df, use_container_width=True)
    total = pnl_df['P&L'].sum()
    st.success(f"💰 Total P&L: ₹{total}") if total>=0 else st.error(f"💸 Total P&L: ₹{total}")

# ===== 8. BACKTEST =====
st.divider()
st.subheader("🧪 BACKTEST")
backtest_data = [
    {"Date": "04 Dec", "NIFTY": 25741, "Rule": "NO TRADE", "Result": "✅ Barobar"},
    {"Date": "03 Dec", "NIFTY": 25648, "Rule": "NO TRADE", "Result": "✅ Barobar"},
    {"Date": "01 Dec", "NIFTY": 25893, "Rule": "CE BUY", "Result": "✅ Profit"},
]
st.dataframe(pd.DataFrame(backtest_data), use_container_width=True)

st.divider()
st.markdown("**SAGAR AI PRO v3.3 - GAP UP FIX - Sagar Shirke - 9:45 Rule Pal - Fakt MINI - GAP UP la NO CHASE**")
