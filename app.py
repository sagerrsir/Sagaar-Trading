# 🔥 SAGAR AI - ALL IN ONE - EKACH CODE - TIME WISE CLICK
# A + B + C - Tighe Ekatra - Ekach Jagyavar

!pip install yfinance streamlit -q

import yfinance as yf
import pandas as pd
from datetime import datetime
import ipywidgets as widgets
from IPython.display import display, clear_output

print("🔥 SAGAR AI - ALL IN ONE APP TAYAR AAHE...")
print("Khali 3 Button yetil - Tyavar CLICK kar")

# ===== TUZE LEVELS - ROJ SAKALI ITHECH BADAL =====
RES = 25809
SUP = 25483
BANK_RES = 64383
BANK_SUP = 64199
# ================================================

output = widgets.Output()

# ===== BUTTON 1 - CODE B - SAKALI 9:15 =====
btn_signal = widgets.Button(description="📱 9:15 - DAILY SIGNAL", button_style='info', layout=widgets.Layout(width='100%', height='50px'))
# ===== BUTTON 2 - CODE A - SAKALI 9:45 =====
btn_bot = widgets.Button(description="🤖 9:45 - TRADING BOT", button_style='success', layout=widgets.Layout(width='100%', height='50px'))
# ===== BUTTON 3 - CODE C - SANDHYAKALI =====
btn_money = widgets.Button(description="💰 SANDHYAKALI - MONEY PLAN", button_style='warning', layout=widgets.Layout(width='100%', height='50px'))

def show_signal(b):
    with output:
        clear_output()
        print("📱 ===== DAILY SIGNAL - 9:15 =====\n")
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
                print(f"📊 {name}: {close:.2f} ({chg:+.2f}%) | EMA9: {ema9:.2f} | EMA21: {ema21:.2f}")
                if close > ema9 > ema21:
                    print(f"   ✅ STRONG BUY - CE BAGH\n")
                elif close < ema9 < ema21:
                    print(f"   🔻 STRONG SELL - PE BAGH\n")
                else:
                    print(f"   🟡 WAIT - SIDEWAYS\n")
            except Exception as e:
                print(f"{name} - Data nahi milala")
        print(f"🎯 AAJCHA FINAL: NIFTY {RES} var CE, {SUP} khali PE | BANK {BANK_RES} var BUY, {BANK_SUP} khali SELL")
        print("⏰ 9:45 aadhi NO TRADE")

def show_bot(b):
    with output:
        clear_output()
        print("🤖 ===== TRADING BOT - 9:45 =====\n")
        try:
            df = yf.download("^NSEI", period="1d", interval="5m", progress=False)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            df = df.dropna()
            price = float(df['Close'].iloc[-1])
            now = datetime.now().strftime("%H:%M")
            print(f"🕐 VEL: {now} | 📊 NIFTY: {price:.2f}")
            print(f"🎯 RES: {RES} | SUP: {SUP}\n")
            if price > RES:
                print(f"🟢 CE BUY KAR - ENTRY {price:.2f}")
                print(f"🛑 SL: {RES-69:.2f} | 🎯 TGT 1: {price+111:.2f} | TGT 2: {price+211:.2f}")
                print("📦 1 Lot - Risk Rs 750")
            elif price < SUP:
                print(f"🔴 PE BUY KAR - ENTRY {price:.2f}")
                print(f"🛑 SL: {SUP+67:.2f} | 🎯 TGT 1: {price-103:.2f} | TGT 2: {price-183:.2f}")
                print("📦 1 Lot - Risk Rs 750")
            else:
                print(f"🟡 WAIT KAR - MADHE AAHE - NO TRADE")
                print(f"RES pasun {RES-price:.2f} point | SUP pasun {price-SUP:.2f} point")
        except Exception as e:
            print("Data nahi milala - Parat try kar")

def show_money(b):
    with output:
        clear_output()
        print("💰 ===== MONEY PLAN - SANDHYAKALI =====\n")
        # Tuze number ithe badal
        roj_kamav = 500
        mahina_sip = 5000
        varsh = 3
        mahina_trading = roj_kamav * 20
        varsh_trading = mahina_trading * 12 * varsh
        print(f"📈 TRADING: Roj Rs {roj_kamav} x 20 divas = Rs {mahina_trading}/Mahina")
        print(f"   {varsh} Varshat: Rs {varsh_trading:,}\n")
        r = 0.12/12; n = 12*varsh
        sip_total = mahina_sip * (((1+r)**n - 1)/r) * (1+r)
        sip_lavlela = mahina_sip * n
        print(f"🏦 SIP: Tu lavshil Rs {sip_lavlela:,} | Total Honar Rs {sip_total:,.0f} | Fayda Rs {sip_total-sip_lavlela:,.0f}\n")
        total = varsh_trading + sip_total
        print(f"🔥 TOTAL {varsh} VARSHANANTAR: Rs {total:,.0f}")
        print("\n⚠️ RULE: Profit cha 50% SIP la tak | Loss zala tar tya divshi parat trade nako")

btn_signal.on_click(show_signal)
btn_bot.on_click(show_bot)
btn_money.on_click(show_money)

display(btn_signal)
display(btn_bot)
display(btn_money)
display(output)
print("\n👆 VAR 3 BUTTON AAHE - JYA VELELA JE PAHIJE TEVA TE DAB")
