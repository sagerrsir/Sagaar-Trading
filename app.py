import streamlit as st
import pandas as pd
import yfinance as yf
from datetime import datetime, time
import pytz

st.set_page_config(page_title="SAGAR AI PRO v3.5 - CRUDE FIX", layout="wide")
st.title("🔥 SAGAR AI PRO v3.5 - CRUDE POSITION FIX")

ist = pytz.timezone('Asia/Kolkata')
now = datetime.now(ist)
st.info(f"🕒 Aata: {now.strftime('%H:%M:%S')} | Date: {now.strftime('%d %b %Y')}")

if st.button("🔄 Reset Kar"):
    st.session_state.signal_945 = None
    st.session_state.positions = []
    st.rerun()

# ===== USDINR + LIVE =====
try:
    usdinr_df = yf.Ticker("USDINR=X").history(period="1d", interval="5m")
    USDINR = round(float(usdinr_df['Close'].iloc[-1]), 2) if not usdinr_df.empty else 92.54
except:
    USDINR = 92.54

st.subheader("📊 LIVE MARKET - MCX BHAVAT")
col1, col2, col3, col4 = st.columns(4)
try:
    nifty = yf.Ticker("^NSEI").history(period="1d", interval="5m")
    bank = yf.Ticker("^NSEBANK").history(period="1d", interval="5m")
    wti = yf.Ticker("CL=F").history(period="1d", interval="5m")
    nifty_price = round(float(nifty['Close'].iloc[-1]), 2) if not nifty.empty else 25921.00
    bank_price = round(float(bank['Close'].iloc[-1]), 2) if not bank.empty else 64266.00
    wti_usd = round(float(wti['Close'].iloc[-1]), 2) if not wti.empty else 82.01
    # MCX CRUDE = WTI * USDINR
    mcx_crude = round(wti_usd * USDINR, 2)
except:
    nifty_price, bank_price, wti_usd, mcx_crude = 25921.00, 64266.00, 82.01, 7588.00

col1.metric("NIFTY", f"{nifty_price:.2f}", "Res: 26000 | Sup: 25800")
col2.metric("BANKNIFTY", f"{bank_price:.2f}", "Res: 64500 | Sup: 64000")
col3.metric("CRUDE MCX (₹)", f"₹{mcx_crude:.2f}", f"WTI ${wti_usd} x ₹{USDINR}")
col4.metric("USD/INR", f"₹{USDINR}", "Dollar Rate")

st.success(f"📌 CRUDE MCX Aata: ₹{mcx_crude} - Tuzya Broker madhe ₹7615 chya javal asel - 10-20 cha farak chalto - Dollar Rate mule")
st.warning("⚠️ CRUDE MINI RULE: ₹7720 la DIP BUY - SL ₹7620 - Target ₹7900 - Fakt 1 Lot MINI - Aata 7615 aahe mhanje SL chya khali aahe - BUY nako - 7620 var gela tarach BUY")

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

# ===== LTP FUNCTION - CRUDE FIX - HECH MAIN AAHE =====
def get_ltp(stock_name):
    try:
        if stock_name == "CRUDEOILM":
            # WTI * USDINR = MCX Crude ₹ madhe
            df = yf.Ticker("CL=F").history(period="1d", interval="5m")
            wti = float(df['Close'].iloc[-1]) if not df.empty else 82.01
            return round(wti * USDINR, 2)
        elif stock_name == "GOLDM":
            df = yf.Ticker("GC=F").history(period="1d", interval="5m")
            gold_usd = float(df['Close'].iloc[-1]) if not df.empty else 4200
            # Gold MCX = Gold USD / 31.1035 * 10 * USDINR / 1000 approx - Simplify: GC * USDINR * 0.32
            return round(gold_usd * USDINR * 0.3215 / 10, 2)
        elif stock_name == "SILVERM":
            df = yf.Ticker("SI=F").history(period="1d", interval="5m")
            sil = float(df['Close'].iloc[-1]) if not df.empty else 58
            return round(sil * USDINR, 2)
        elif stock_name in ["NIFTY CE","NIFTY PE"]:
            return nifty_price
        else:
            sym_map2 = {"SBIN":"SBIN.NS","HDFC Bank":"HDFCBANK.NS","ICICI":"ICICIBANK.NS","TCS":"TCS.NS","Infosys":"INFY.NS","Reliance":"RELIANCE.NS","Axis":"AXISBANK.NS","Titan":"TITAN.NS","HAL":"HAL.NS","BEL":"BEL.NS","ITC":"ITC.NS","TATA MOTORS":"TATAMOTORS.NS"}
            sym = sym_map2.get(stock_name, "SBIN.NS")
            df = yf.Ticker(sym).history(period="1d", interval="5m")
            return round(float(df['Close'].iloc[-1]), 2) if not df.empty else 0
    except:
        return 0

# ===== POSITION - BUY OPTION =====
st.divider()
st.header("🟢 LIVE POSITION - BUY / SELL - CRUDE SAHIT")
if "positions" not in st.session_state:
    st.session_state.positions = []
if "trades" not in st.session_state:
    st.session_state.trades = []

c1, c2, c3, c4, c5 = st.columns(5)
with c1:
    buy_stock = st.selectbox("Stock Nivad:", ["CRUDEOILM","SBIN","HDFC Bank","ICICI","TCS","Infosys","Reliance","Axis","Titan","HAL","BEL","ITC","TATA MOTORS","NIFTY CE","NIFTY PE","GOLDM","SILVERM"])
with c2:
    buy_type = st.selectbox("BUY / SELL:", ["BUY","SELL"])
with c3:
    buy_qty = st.number_input("Qty / Lot:", min_value=1, value=1)
with c4:
    live_price = get_ltp(buy_stock)
    st.write(f"**Live: ₹{live_price}**")
    # CRUDE sathi default 7615 chya javal yeil
    buy_price_input = st.number_input("Entry Price (₹):", value=float(live_price) if live_price>0 else 0.0)
with c5:
    st.write(" ")
    st.write(" ")
    if st.button("🟢 BUY / SELL - POSITION GHE", use_container_width=True):
        if buy_price_input > 0:
            # CRUDE sathi SL / Target vegle - MINI sathi ₹100 SL
            if buy_stock == "CRUDEOILM":
                sl = round(buy_price_input - 100, 2) if buy_type=="BUY" else round(buy_price_input + 100, 2)
                tgt = round(buy_price_input + 180, 2) if buy_type=="BUY" else round(buy_price_input - 180, 2)
            else:
                sl = round(buy_price_input*0.99, 2) if buy_type=="BUY" else round(buy_price_input*1.01, 2)
                tgt = round(buy_price_input*1.02, 2) if buy_type=="BUY" else round(buy_price_input*0.98, 2)
            st.session_state.positions.append({"Stock": buy_stock, "Type": buy_type, "Qty": buy_qty, "Entry": buy_price_input, "SL": sl, "Target": tgt, "Time": now.strftime("%H:%M:%S")})
            st.success(f"✅ POSITION LAGLI! {buy_stock} {buy_type} {buy_qty} @ ₹{buy_price_input} - SL ₹{sl} - Target ₹{tgt}")
            st.rerun()
        else:
            st.error("Price 0 aahe")

# LIVE POSITIONS
if st.session_state.positions:
    st.subheader("📋 Chaloo Positions - Live P&L")
    pos_rows = []
    for i, p in enumerate(st.session_state.positions):
        ltp_now = get_ltp(p["Stock"])
        # CRUDE MINI madhe 1 Lot = 100 - P&L = (Live-Entry)*Qty*100 / 10? - MINI sathi simplify: 1 Lot = 10 points = ₹100 per 10 points
        # Tuzya sathi: CRUDEOILM 1 Lot = 10 Quantity - 1 point = ₹10
        multiplier = 10 if p["Stock"]=="CRUDEOILM" else 1
        if p["Stock"] in ["GOLDM","SILVERM"]:
            multiplier = 10
        if p["Type"]=="BUY":
            pnl = round((ltp_now - p["Entry"])*p["Qty"]*multiplier, 2)
        else:
            pnl = round((p["Entry"] - ltp_now)*p["Qty"]*multiplier, 2)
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
    st.success(f"💰 Total Live P&L: ₹{total_pnl}") if total_pnl>=0 else st.error(f"💸 Total Live P&L: ₹{total_pnl}")
    for i, p in enumerate(list(st.session_state.positions)):
        col_a, col_b = st.columns([3,1])
        with col_a:
            st.write(f"{i+1}. {p['Stock']} {p['Type']} {p['Qty']} @ ₹{p['Entry']}")
        with col_b:
            if st.button(f"❌ EXIT - {p['Stock']} #{i+1}", key=f"exit_{i}"):
                exit_price = get_ltp(p["Stock"])
                multiplier = 10 if p["Stock"]=="CRUDEOILM" else 1
                pnl_exit = round((exit_price - p["Entry"])*p["Qty"]*multiplier, 2) if p["Type"]=="BUY" else round((p["Entry"] - exit_price)*p["Qty"]*multiplier, 2)
                st.session_state.trades.append({"Date": now.strftime("%d-%b"), "Time": now.strftime("%H:%M:%S"), "Stock": p["Stock"], "Type": p["Type"], "Qty": p["Qty"], "P&L": pnl_exit})
                st.session_state.positions.pop(i)
                st.success(f"✅ EXIT Zala @ ₹{exit_price} - P&L ₹{pnl_exit}")
                st.rerun()
else:
    st.info("Aajun kahi Position nahi - Varun CRUDEOILM nivdun BUY dab - Position ithe disel")

# ===== MINI - CRUDE MCX BHAVAT =====
st.divider()
st.header("1️⃣ MINI - MCX BHAVAT - CRUDE FIX")
# Mini table - MCX price ne
try:
    wti_df = yf.Ticker("CL=F").history(period="1d", interval="15m")
    wti_daily = yf.Ticker("CL=F").history(period="5d", interval="1d")
    if not wti_df.empty:
        ltp_mcx = round(float(wti_df['Close'].iloc[-1])*USDINR, 2)
        prev_mcx = round(float(wti_daily['Close'].iloc[-2])*USDINR, 2)
        chg_mcx = round(((ltp_mcx-prev_mcx)/prev_mcx)*100, 2)
        st.write(f"**CRUDEOILM - LTP ₹{ltp_mcx} - Change {chg_mcx}% - Prev ₹{prev_mcx} - USDINR ₹{USDINR}**")
        if ltp_mcx >= 7720:
            st.success("✅ CRUDEOILM - 7720 var aahe - BUY chi tayari - Var BUY Button dab")
        elif ltp_mcx <= 7620:
            st.error(f"🔴 CRUDEOILM - ₹{ltp_mcx} - 7620 chya KHALI aahe - BUY nako - 7620 var gela tarach BUY")
        else:
            st.warning(f"⏳ CRUDEOILM - ₹{ltp_mcx} - 7620-7720 madhe adaklay - WAIT")
except:
    pass

# ===== EQUITY =====
st.divider()
st.header("2️⃣ EQUITY")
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
            order = f"GAP UP - Gheu nako"
        elif gap_chg <= -0.8:
            signal = "🟡 GAP DOWN - WAIT"
            t = "09:15"
            order = f"GAP DOWN - WAIT"
        elif chg >= 0.8:
            signal = "✅ BUY"
            t = breakout_time
            order = f"BUY @ ₹{ltp} - {t} la BUY aala - Var BUY Button dabun ghe"
        elif chg <= -0.8:
            signal = "🔴 SELL"
            t = breakout_time
            order = f"SELL @ ₹{ltp} - {t} la SELL aala"
        else:
            signal = "⏳ WAIT"
            t = "-"
            order = "Farak kami"
        radar_rows.append({"Stock":name,"LTP":ltp,"9:15 Open":day_open,"Change %":chg,"Signal":signal,"BUY/SELL Time":t,"Order":order})
    except:
        pass
if radar_rows:
    st.dataframe(pd.DataFrame(radar_rows).sort_values("Change %", ascending=False), use_container_width=True)

# ===== P&L DIARY =====
st.divider()
st.subheader("💰 P&L DIARY - Band Zalelya Trades")
if st.session_state.trades:
    pnl_df = pd.DataFrame(st.session_state.trades)
    st.dataframe(pnl_df, use_container_width=True)
    total = pnl_df['P&L'].sum()
    st.success(f"💰 Total P&L: ₹{total}") if total>=0 else st.error(f"💸 Total P&L: ₹{total}")
else:
    st.info("Aajun Band Trade nahi")

st.divider()
st.markdown("**SAGAR AI PRO v3.5 - CRUDE FIX - Sagar Shirke - Fakt MINI**")
