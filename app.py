import streamlit as st
import pandas as pd
import yfinance as yf
from datetime import datetime, time
import pytz

st.set_page_config(page_title="SAGAR AI PRO v3.4 - BUY BUTTON", layout="wide")
st.title("🔥 SAGAR AI PRO v3.4 - BUY BUTTON + POSITION")

ist = pytz.timezone('Asia/Kolkata')
now = datetime.now(ist)
st.info(f"🕒 Aata: {now.strftime('%H:%M:%S')} | Date: {now.strftime('%d %b %Y')}")

if st.button("🔄 Udya Sathi Reset Kar"):
    st.session_state.signal_945 = None
    st.session_state.positions = []
    st.rerun()

# ===== LIVE MARKET =====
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

col1.metric("NIFTY", f"{nifty_price:.2f}", "Res: 26000 | Sup: 25800")
col2.metric("BANKNIFTY", f"{bank_price:.2f}", "Res: 64500 | Sup: 64000")
col3.metric("CRUDE WTI", f"${crude_price:.2f}", "Padtoy - Changla")

# ===== 9:45 ALERT =====
st.divider()
st.subheader("⏰ 9:45 ALERT")
current_time = now.time()
alert_time = time(9, 45)
if "signal_945" not in st.session_state:
    st.session_state.signal_945 = None
    st.session_state.signal_time = None
if current_time < time(9, 15):
    st.warning("⏳ Market ughadla nahi - 9:45 paryant WAIT")
elif current_time < alert_time:
    st.warning(f"⏳ WAIT KAR - 9:45 paryant kahich gheu nako - Aata {now.strftime('%H:%M')}")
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
        st.success(f"🚀 9:45 SIGNAL: 25800 CE BUY - SL: 25600 - Target: 25990 / 26100")
    elif sig == "PE":
        st.error(f"🔻 9:45 SIGNAL: 25450 PE BUY - SL: 25730 - Target: 25200 / 25000")
    else:
        st.info(f"🟡 9:45 SIGNAL: NO TRADE - WAIT")

# ===== POSITIONS - NAVIN - BUY OPTION ITHE AAHE =====
st.divider()
st.header("🟢 LIVE POSITION - BUY / SELL OPTION")
st.caption("Day madhe Position milali ki ithe BUY dabaycha - Position lagel - P&L live disel")

if "positions" not in st.session_state:
    st.session_state.positions = []
if "trades" not in st.session_state:
    st.session_state.trades = []

# LTP kadhayla function
def get_ltp(sym):
    try:
        df = yf.Ticker(sym).history(period="1d", interval="5m")
        return round(float(df['Close'].iloc[-1]), 2) if not df.empty else 0
    except:
        return 0

# ===== BUY FORM =====
c1, c2, c3, c4, c5 = st.columns(5)
with c1:
    buy_stock = st.selectbox("Stock Nivad:", ["SBIN","HDFC Bank","ICICI","TCS","Infosys","Reliance","Axis","Titan","HAL","BEL","ITC","TATA MOTORS","NIFTY CE","NIFTY PE","CRUDEOILM","GOLDM","SILVERM"])
with c2:
    buy_type = st.selectbox("BUY / SELL:", ["BUY","SELL"])
with c3:
    buy_qty = st.number_input("Qty:", min_value=1, value=10)
with c4:
    # Live LTP dakhav
    sym_map = {"SBIN":"SBIN.NS","HDFC Bank":"HDFCBANK.NS","ICICI":"ICICIBANK.NS","TCS":"TCS.NS","Infosys":"INFY.NS","Reliance":"RELIANCE.NS","Axis":"AXISBANK.NS","Titan":"TITAN.NS","HAL":"HAL.NS","BEL":"BEL.NS","ITC":"ITC.NS","TATA MOTORS":"TATAMOTORS.NS","NIFTY CE":"^NSEI","NIFTY PE":"^NSEI","CRUDEOILM":"CL=F","GOLDM":"GC=F","SILVERM":"SI=F"}
    live_price = get_ltp(sym_map.get(buy_stock, "SBIN.NS"))
    st.write(f"**Live: ₹{live_price}**")
    buy_price_input = st.number_input("Entry Price (₹):", value=float(live_price) if live_price>0 else 0.0)
with c5:
    st.write(" ")
    st.write(" ")
    # HAACH TO BUY BUTTON - JO AD HOT NAVTA
    if st.button("🟢 BUY / SELL - POSITION GHE", use_container_width=True):
        if buy_price_input > 0:
            sl = round(buy_price_input*0.99, 2) if buy_type=="BUY" else round(buy_price_input*1.01, 2)
            tgt = round(buy_price_input*1.02, 2) if buy_type=="BUY" else round(buy_price_input*0.98, 2)
            st.session_state.positions.append({"Stock": buy_stock, "Type": buy_type, "Qty": buy_qty, "Entry": buy_price_input, "SL": sl, "Target": tgt, "Time": now.strftime("%H:%M:%S")})
            st.success(f"✅ POSITION LAGLI! {buy_stock} {buy_type} {buy_qty} @ ₹{buy_price_input} - SL ₹{sl} - Target ₹{tgt}")
            st.rerun()
        else:
            st.error("Price 0 aahe - Live price yeude")

# ===== LIVE POSITIONS TABLE + EXIT BUTTON =====
if st.session_state.positions:
    st.subheader("📋 Chaloo Positions - Live P&L")
    pos_rows = []
    for i, p in enumerate(st.session_state.positions):
        sym = sym_map.get(p["Stock"], "SBIN.NS")
        ltp_now = get_ltp(sym)
        # NIFTY CE/PE sathi NIFTY price vapra
        if p["Stock"] in ["NIFTY CE","NIFTY PE"]:
            ltp_now = nifty_price
        if p["Type"]=="BUY":
            pnl = round((ltp_now - p["Entry"])*p["Qty"], 2)
        else:
            pnl = round((p["Entry"] - ltp_now)*p["Qty"], 2)
        # SL / Target hit?
        status = "🟢 CHALU"
        if p["Type"]=="BUY" and ltp_now <= p["SL"]:
            status = "🔴 SL HIT - VIK"
        elif p["Type"]=="BUY" and ltp_now >= p["Target"]:
            status = "🟢 TARGET HIT - VIK"
        elif p["Type"]=="SELL" and ltp_now >= p["SL"]:
            status = "🔴 SL HIT - VIK"
        elif p["Type"]=="SELL" and ltp_now <= p["Target"]:
            status = "🟢 TARGET HIT - VIK"
        pos_rows.append({"No": i+1, "Stock": p["Stock"], "Type": p["Type"], "Qty": p["Qty"], "Entry": p["Entry"], "Live": ltp_now, "SL": p["SL"], "Target": p["Target"], "P&L (₹)": pnl, "Status": status, "Time": p["Time"]})
    pos_df = pd.DataFrame(pos_rows)
    st.dataframe(pos_df, use_container_width=True)
    total_pnl = pos_df["P&L (₹)"].sum()
    if total_pnl >= 0:
        st.success(f"💰 Total Live P&L: ₹{total_pnl}")
    else:
        st.error(f"💸 Total Live P&L: ₹{total_pnl}")

    # EXIT BUTTONS - Pratyek position sathi
    st.write("**Position Band Karaychi asel tar khalcha Button dab:**")
    for i, p in enumerate(list(st.session_state.positions)):
        col_a, col_b = st.columns([3,1])
        with col_a:
            st.write(f"{i+1}. {p['Stock']} {p['Type']} {p['Qty']} @ ₹{p['Entry']}")
        with col_b:
            if st.button(f"❌ EXIT - {p['Stock']} #{i+1}", key=f"exit_{i}"):
                sym = sym_map.get(p["Stock"], "SBIN.NS")
                exit_price = get_ltp(sym)
                if p["Stock"] in ["NIFTY CE","NIFTY PE"]:
                    exit_price = nifty_price
                if p["Type"]=="BUY":
                    pnl_exit = round((exit_price - p["Entry"])*p["Qty"], 2)
                else:
                    pnl_exit = round((p["Entry"] - exit_price)*p["Qty"], 2)
                st.session_state.trades.append({"Date": now.strftime("%d-%b"), "Time": now.strftime("%H:%M:%S"), "Stock": p["Stock"], "Type": p["Type"], "Qty": p["Qty"], "P&L": pnl_exit})
                st.session_state.positions.pop(i)
                st.success(f"✅ EXIT Zala @ ₹{exit_price} - P&L ₹{pnl_exit}")
                st.rerun()
else:
    st.info("Aajun kahi Position nahi - Varun Stock nivdun BUY dab - Position ithe disel")

# ===== EQUITY - GAP FIX =====
st.divider()
st.header("2️⃣ EQUITY - KHARA BREAKOUT TIME + GAP UP FIX")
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
        breakout_time = "-"
        for idx, row in df_intra.iterrows():
            c = ((row['Close'] - prev_close) / prev_close) * 100
            if c >= 0.8 or c <= -0.8:
                bt_ist = idx.tz_convert('Asia/Kolkata') if idx.tzinfo else idx
                breakout_time = bt_ist.strftime("%H:%M")
                break
        if gap_chg >= 0.8:
            signal = "🟡 GAP UP - NO CHASE"
            t = "09:15"
            order = f"GAP UP - Aata gheu nako - Dip @ ₹{round(prev_close*1.005,2)} la ghe"
        elif gap_chg <= -0.8:
            signal = "🟡 GAP DOWN - WAIT"
            t = "09:15"
            order = f"GAP DOWN - WAIT"
        elif chg >= 0.8:
            signal = "✅ BUY"
            t = breakout_time
            qty = int(10000 // ltp) if ltp>0 else 1
            order = f"BUY {qty} @ ₹{ltp} - {t} la BUY aala - SL ₹{round(ltp*0.99,2)} - Target ₹{round(ltp*1.02,2)} - Var BUY Button dabun ghe"
        elif chg <= -0.8:
            signal = "🔴 SELL"
            t = breakout_time
            qty = int(10000 // ltp) if ltp>0 else 1
            order = f"SELL {qty} @ ₹{ltp} - {t} la SELL aala - SL ₹{round(ltp*1.01,2)} - Target ₹{round(ltp*0.98,2)}"
        else:
            signal = "⏳ WAIT"
            t = "-"
            order = "Farak kami"
        radar_rows.append({"Stock":name,"LTP":ltp,"9:15 Open":day_open,"Change %":chg,"Score":score,"Signal":signal,"BUY/SELL Time":t,"Order":order})
    except:
        pass
radar_df = pd.DataFrame(radar_rows).sort_values("Change %", ascending=False) if radar_rows else pd.DataFrame()
if not radar_df.empty:
    st.dataframe(radar_df, use_container_width=True)
    b = len(radar_df[radar_df['Signal']=="✅ BUY"])
    st.write(f"📋 SUMMARY: ✅ KHARA BUY: {b} - Var BUY Button varun ghe")

# ===== MINI =====
st.divider()
st.header("1️⃣ MINI - FAKT MINI")
st.success("📌 CRUDE MINI RULE: ₹7720 DIP BUY - SL ₹7620 - Target ₹7900 - Fakt 1 Lot MINI - Var BUY Button varun ghe")

# ===== P&L DIARY - BAND ZALELYA TRADES =====
st.divider()
st.subheader("💰 P&L DIARY - Band Zalelya Trades")
if st.session_state.trades:
    pnl_df = pd.DataFrame(st.session_state.trades)
    st.dataframe(pnl_df, use_container_width=True)
    total = pnl_df['P&L'].sum()
    st.success(f"💰 Total P&L: ₹{total}") if total>=0 else st.error(f"💸 Total P&L: ₹{total}")
else:
    st.info("Aajun kahi Band Trade nahi - EXIT dabla ki ithe yeil")

st.divider()
st.markdown("**SAGAR AI PRO v3.4 - BUY BUTTON - Sagar Shirke - 9:45 Rule Pal - Fakt MINI**")
