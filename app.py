import time
import streamlit as st
from nsepython import nse_optionchain_scrapper
import yfinance as yf
import pandas as pd
import requests

import streamlit.components.v1 as components
st.set_page_config(page_title="NSE Style Terminal", layout="wide")




st.markdown("""
<style>
.metric-box {background: #1e222d; padding: 15px; border-radius: 10px; border: 1px solid #333; text-align: center;}
.metric-label {color: #9aa4b2; font-size: 12px; font-weight: bold;}
.metric-value {color: white; font-size: 24px; font-weight: bold;}
.buy-box {background: #0e3b2e; padding: 20px; border-radius: 10px; text-align: center; color: #00ff9d; font-size: 24px; font-weight: bold; border: 2px solid #00ff9d;}
.sell-box {background: #3b0e0e; padding: 20px; border-radius: 10px; text-align: center; color: #ff4d4d; font-size: 24px; font-weight: bold; border: 2px solid #ff4d4d;}
.wait-box {background: #3b320e; padding: 20px; border-radius: 10px; text-align: center; color: #ffcc00; font-size: 24px; font-weight: bold; border: 2px solid #ffcc00;}
.ticker-tape {background: #1e222d; padding: 10px; border-radius: 8px; border: 1px solid #333; color: white;}
.target-box {background: #1e222d; padding: 15px; border-radius: 10px; border: 1px solid #444; color: white;}
</style>
""", unsafe_allow_html=True)

st.markdown("## 🇮🇳 NSE • BSE • NYSE • CRYPTO • MCX - PRO TERMINAL")
st.markdown("India 5000+ | US All | Crypto All | Commodity | Scalping + Intraday + Swing + Long Term")

components.html("""<div class="tradingview-widget-container"><div class="tradingview-widget-container__widget"></div><script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-ticker-tape.js" async>{"symbols": [{"proName": "BINANCE:BTCUSDT", "title": "BTC"}, {"proName": "BINANCE:ETHUSDT", "title": "ETH"}, {"proName": "NSE:NIFTY", "title": "NIFTY"}], "colorTheme": "dark", "displayMode": "adaptive", "locale": "in"}</script></div>""", height=70)

# --- MODE SELECTOR - YE NAYA HAI ---
st.markdown("### 🎯 Pehle Apna Style Chuno - Scalping, Intraday ya Swing?")
mode = st.radio("Mode", ["⚡ Scalping (1 Min)", "⚡ Scalping (3 Min)", "⚡ Scalping (5 Min)", "📈 Intraday (Aaj)", "📊 Swing", "💰 Long Term"])

# Mode ke hisaab se Timeframe aur Target %
if "Scalping (1 Min)" in mode:
    period, interval = "2d", "1m"
    tgt1_pct, tgt2_pct, sl_pct = 0.15, 0.30, 0.15
    mode_txt = "Scalping - 1 Min - Ekdum Fast"
elif "Scalping (3 Min)" in mode:
    period, interval = "5d", "3m"
    tgt1_pct, tgt2_pct, sl_pct = 0.25, 0.50, 0.20
    mode_txt = "Scalping - 3 Min - Fast"
elif "Scalping (5 Min)" in mode:
    period, interval = "5d", "5m"
    tgt1_pct, tgt2_pct, sl_pct = 0.40, 0.80, 0.30
    mode_txt = "Scalping - 5 Min - Jaldi nikalna hai"
elif "Intraday" in mode:
    period, interval = "5d", "1h"
    tgt1_pct, tgt2_pct, sl_pct = 1.0, 2.0, 0.7
    mode_txt = "Intraday - Aaj hi kharidna aur bechna"
elif "Swing" in mode:
    period, interval = "6mo", "1d"
    tgt1_pct, tgt2_pct, sl_pct = 5.0, 9.0, 3.0
    mode_txt = "Swing - 1-2 Hafte hold karna hai"
else:
    period, interval = "2y", "1wk"
    tgt1_pct, tgt2_pct, sl_pct = 15.0, 30.0, 8.0
    mode_txt = "Long Term - Mahino / Saal ke liye Investment"

st.info(f"Mode: {mode_txt} | Target: {tgt1_pct}% / {tgt2_pct}% | Stoploss: {sl_pct}%")

def get_quick(t):
    try:
        # --- GROWW LIVE ---
        try:
            sym = t.replace(".NS","").replace("^","").replace("NSEI","NIFTY")
            p2 = get_groww_ltp(sym)
            if p2:
                return f"🟢 {p2:.2f} (LIVE)"
        except: pass
        d = yf.download(t, period="2d", interval="1d", progress=False, auto_adjust=True)
        if d is not None and not d.empty:
            if isinstance(d.columns, pd.MultiIndex): d.columns = d.columns.get_level_values(0)
            p = float(d["Close"].iloc[-1]); pr = float(d["Close"].iloc[-2]) if len(d) > 1 else p
            ch = (p-pr)/pr*100 if pr != 0 else 0
            return f"{'🟢' if ch>=0 else '🔴'} {p:.2f} ({ch:+.2f}%)"
    except Exception: return "Loading..."
    return "Loading..."

t1, t2, t3, t4, t5 = st.columns(5)
with t1: st.markdown(f"<div class='ticker-tape'><b>NIFTY 50</b><br>{get_quick('^NSEI')}</div>", unsafe_allow_html=True)
with t2: st.markdown(f"<div class='ticker-tape'><b>SENSEX</b><br>{get_quick('^BSESN')}</div>", unsafe_allow_html=True)
with t3: st.markdown(f"<div class='ticker-tape'><b>BANK NIFTY</b><br>{get_quick('^NSEBANK')}</div>", unsafe_allow_html=True)
with t4: st.markdown(f"<div class='ticker-tape'><b>GOLD</b><br>{get_quick('GC=F')}</div>", unsafe_allow_html=True)
with t5: st.markdown(f"<div class='ticker-tape'><b>BTC</b><br>{get_quick('BTC-USD')}</div>", unsafe_allow_html=True)

if "cat" not in st.session_state: st.session_state.cat = "INDIA"
c1, c2, c3, c4, c5 = st.columns(5)
with c1:
    if st.button("🇮🇳 INDIA", use_container_width=True): st.session_state.cat = "INDIA"
with c2:
    if st.button("🇺🇸 US", use_container_width=True): st.session_state.cat = "US"
with c3:
    if st.button("🪙 CRYPTO", use_container_width=True): st.session_state.cat = "CRYPTO"
with c4:
    if st.button("🥇 COMMODITY", use_container_width=True): st.session_state.cat = "COMMODITY"
with c5:
    if st.button("📊 INDEX", use_container_width=True): st.session_state.cat = "INDEX"

QUICK = {
    "INDIA": ["RELIANCE", "TCS", "INFY", "HDFCBANK", "SBIN", "ITC", "TATAMOTORS", "SUZLON", "IRFC", "SWIGGY", "ZOMATO", "TITAN", "PAYTM", "NESTLEIND"],
    "US": ["AAPL", "MSFT", "GOOGL", "META", "TSLA", "NVDA", "AMZN", "NFLX", "AMD", "COIN", "PLTR", "UBER"],
    "CRYPTO": ["BTC", "ETH", "SOL", "DOGE", "XRP", "ADA", "LTC", "BNB", "SHIB", "PEPE", "AVAX", "LINK"],
    "COMMODITY": ["GOLD", "SILVER", "CRUDE", "NATGAS", "COPPER", "ALUMINIUM"],
    "INDEX": ["NIFTY", "BANKNIFTY", "SENSEX", "FINNIFTY"]
}
cols = st.columns(7)
for i, s in enumerate(QUICK[st.session_state.cat]):
    if cols[i % 7].button(s, key=f"q_{st.session_state.cat}_{s}", use_container_width=True):
        st.session_state.selected = s

FRIENDLY = {
    "TESLA": "TSLA", "APPLE": "AAPL", "GOOGLE": "GOOGL", "FACEBOOK": "META", "MICROSOFT": "MSFT", "AMAZON": "AMZN", "NETFLIX": "NFLX", "NVIDIA": "NVDA",
    "DISNEY": "DIS", "COCACOLA": "KO", "COKE": "KO", "PEPSI": "PEP", "WALMART": "WMT", "NIKE": "NKE", "STARBUCKS": "SBUX", "BOEING": "BA", "FORD": "F", "UBER": "UBER", "AIRBNB": "ABNB", "SPOTIFY": "SPOT", "PALANTIR": "PLTR", "COINBASE": "COIN",
    "NIFTY": "^NSEI", "BANKNIFTY": "^NSEBANK", "FINNIFTY": "NIFTY_FIN_SERVICE.NS", "SENSEX": "^BSESN", "ZOMATO": "ETERNAL.NS", "NESTLE": "NESTLEIND.NS", "INFOSYS": "INFY.NS", "ADANI": "ADANIENT.NS",
    "GOLD": "GC=F", "SILVER": "SI=F", "CRUDE": "CL=F", "CRUDEOIL": "CL=F", "NATGAS": "NG=F", "NATURALGAS": "NG=F", "COPPER": "HG=F", "ALUMINIUM": "ALI=F",
    "BITCOIN": "BTC-USD", "ETHEREUM": "ETH-USD", "DOGECOIN": "DOGE-USD", "SOLANA": "SOL-USD", "RIPPLE": "XRP-USD", "CARDANO": "ADA-USD", "LITECOIN": "LTC-USD", "POLYGON": "MATIC-USD",
    "BTC": "BTC-USD", "ETH": "ETH-USD", "SOL": "SOL-USD", "DOGE": "DOGE-USD", "XRP": "XRP-USD", "ADA": "ADA-USD", "LTC": "LTC-USD", "BNB": "BNB-USD", "SHIB": "SHIB-USD", "PEPE": "PEPE-USD", "AVAX": "AVAX-USD", "LINK": "LINK-USD",
}
# MCX Live - TradingView ke liye
MCX_TV = {
    "GOLD": "MCX:GOLD1!",
    "SILVER": "MCX:SILVER1!",
    "CRUDE": "MCX:CRUDEOIL1!",
    "COPPER": "MCX:COPPER1!",
    "NATURALGAS": "MCX:NATURALGAS1!",
}
default_sym = st.session_state.get("selected", "NIFTY")
user_input = st.text_input("🔍 Search - Koi bhi Symbol likho", default_sym).upper().strip()
symbol = user_input if user_input else "NIFTY"

def get_data(sym):
    tries = []
    # --- BTC FIX - YAHAN ADD KARO ---
    # BTC likhe to BTC-USD bana do, warna 1 Min pe nahi milega
    crypto_map = {"BTC": "BTC-USD", "ETH": "ETH-USD", "DOGE": "DOGE-USD", "SOL": "SOL-USD", "BNB": "BNB-USD"}
    if sym.upper() in crypto_map:
       sym = crypto_map[sym.upper()]

    if sym in FRIENDLY: tries.append(FRIENDLY[sym])
    tries.append(sym)
    if "." not in sym and "-" not in sym and "^" not in sym and "=" not in sym:
        tries.append(sym + ".NS"); tries.append(sym + ".BO"); tries.append(sym + "-USD"); tries.append(sym + "=F")
    download_interval = interval
    if interval == "3m":
        download_interval = "1m"
    for t in tries:
        try:
            d = yf.download(t, period=period, interval=download_interval, progress=False, auto_adjust=True)
            if d is not None and not d.empty:
                if isinstance(d.columns, pd.MultiIndex): d.columns = d.columns.get_level_values(0)
                d = d.dropna(subset=["Close"])
                # --- TIMEZONE FIX - 1 Min wale error ke liye ---
                try:
                  d.index = pd.to_datetime(d.index).tz_localize(None)
                except Exception:
                  pass
                if interval == "3m" and d is not None and not d.empty:
                    d = d.resample("3min").agg({"Open": "first", "High": "max", "Low": "min", "Close": "last", "Volume": "sum"}).dropna()
                if not d.empty: return d, t
        except Exception: continue
    return None, None

df, ticker = get_data(symbol)
if df is None or df.empty:
    st.error(f"❌ {symbol} nahi mila. Try: TESLA, APPLE, RELIANCE, BTC, GOLD")
    st.stop()
 # MCX Price me Badlo - COMEX -> MCX
if ticker in ["GC=F", "SI=F", "CL=F", "HG=F", "NG=F"]:
    usd_inr = 88.5
    factor = usd_inr
    if ticker == "GC=F":
        factor = usd_inr * 10 / 31.1035
    elif ticker == "SI=F":
        factor = usd_inr * 1000 / 31.1035
    elif ticker == "CL=F":
        factor = usd_inr * 100
    for col in ["Open", "High", "Low", "Close"]:
        df[col] = df[col] * factor
    st.write(f"DEBUG - Ticker={ticker} Factor={factor}")
# Indicator - Moving Average Triple + MACD
# Moving Average Triple 15 9 50 Simple
df["SMA_9"] = df["Close"].rolling(9).mean()
df["SMA_15"] = df["Close"].rolling(15).mean()
df["SMA_50"] = df["Close"].rolling(50).mean()

# MACD 12 26 close 9 EMA
ema12 = df["Close"].ewm(span=12).mean()
ema26 = df["Close"].ewm(span=26).mean()
df["MACD"] = ema12 - ema26
df["MACD_SIGNAL"] = df["MACD"].ewm(span=9).mean()
df["MACD_HIST"] = df["MACD"] - df["MACD_SIGNAL"]
delta = df["Close"].diff()
gain = delta.clip(lower=0).rolling(14).mean()
loss = (-delta.clip(upper=0)).rolling(14).mean()
df["RSI"] = 100 - (100 / (1 + gain / loss))
if "Volume" in df.columns and df["Volume"].sum() > 0:
    df["VWAP"] = (df["Close"] * df["Volume"]).cumsum() / df["Volume"].cumsum()
else:
    df["VWAP"] = df["Close"].rolling(20).mean()
df["VWAP"] = df["VWAP"].bfill()

last = df.iloc[-1]
prev = df.iloc[-2] if len(df) > 1 else last
price = float(last["Close"])
prev_price = float(prev["Close"])
change = price - prev_price
change_pct = (change / prev_price * 100) if prev_price != 0 else 0
vwap = float(last["VWAP"])
sma9 = float(last["SMA_9"])
sma15 = float(last["SMA_15"])
sma50 = float(last["SMA_50"])
macd = float(last["MACD"])
macd_sig = float(last["MACD_SIGNAL"])
color = "#00ff9d" if change >= 0 else "#ff4d4d"
arrow = "▲" if change >= 0 else "▼"
rsi = float(last["RSI"]) if "RSI" in last else 50
# Support / Resistance
support = df['Low'].tail(20).min()
resistance = df['High'].tail(20).max()
st.write(f"🟢 Support: {support:.2f} | 🔴 Resistance: {resistance:.2f}")
if "NIFTY" in ticker or "NSEI" in ticker:
    # OI Nikalo
    try:
      oc = nse_optionchain_scrapper('NIFTY')
      ce_oi = oc['records']['data'][0]['CE']['openInterest']
      pe_oi = oc['records']['data'][0]['PE']['openInterest']
      st.write(f"📊 CE OI: {ce_oi} | PE OI: {pe_oi}")
    except:
      st.write("OI Abhi Nahi Mila!")
st.markdown(f"<p style='color:#9aa4b2;'>Ticker: {ticker} | Mode: {mode} | Last: {df.index[-1]}</p>", unsafe_allow_html=True)
import requests
def live_p(t):
    try:
        if t in ["BTC","ETH","SOL","BNB"] or "-USD" in t:
            s = t.replace("-USD","") + "USDT"
            r = requests.get(f"https://data-api.binance.vision/api/v3/ticker/price?symbol={s}", timeout=3).json()
            return float(r["price"])
        return None
    except:
        return None
lp = live_p(ticker)
price = lp if lp else float(last["Close"])
from datetime import datetime
now = datetime.now().strftime("%I:%M:%S %p")
live_sym = "BINANCE:" + ticker.replace("-USD","") + "USDT" if "-USD" in ticker else "NSE:NIFTY" if ticker=="^NSEI" else "NSE:BANKNIFTY" if ticker=="^NSEBANK" else "BSE:SENSEX" if ticker=="^BSESN" else "COMEX:GC1!" if "=F" in ticker else "BSE:" + ticker.replace(".NS","") if ".NS" in ticker else "BSE:" + ticker.replace(".BO","") if ".BO" in ticker else "NASDAQ:" + ticker
components.html(f"""<div class="tradingview-widget-container"><div class="tradingview-widget-container__widget"></div><script type="text/javascript" src="https://s3.tradingview.com/external-embedding/embed-widget-single-quote.js" async>{{"symbol": "{live_sym}", "width": 350, "colorTheme": "dark", "isTransparent": true, "locale": "in"}}</script></div>""", height=110)
m1, m2, m3, m4, m5, m6 = st.columns(6)
with m1: st.markdown(f"<div class='metric-box'><div class='metric-label'>PRICE / LTP</div><div class='metric-value'>{price:.4f}</div></div>", unsafe_allow_html=True)
with m2: st.markdown(f"<div class='metric-box'><div class='metric-label'>VWAP</div><div class='metric-value'>{vwap:.4f}</div></div>", unsafe_allow_html=True)
with m3: st.markdown(f"<div class='metric-box'><div class='metric-label'>SMA 9</div><div class='metric-value'>{sma9:.4f}</div></div>", unsafe_allow_html=True)
with m4: st.markdown(f"<div class='metric-box'><div class='metric-label'>SMA 15</div><div class='metric-value'>{sma15:.4f}</div></div>", unsafe_allow_html=True)
with m5: st.markdown(f"<div class='metric-box'><div class='metric-label'>SMA 50</div><div class='metric-value'>{sma50:.4f}</div></div>", unsafe_allow_html=True)
with m6: st.markdown(f"<div class='metric-box'><div class='metric-label'>RSI (14)</div><div class='metric-value'>{rsi:.1f}</div></div>", unsafe_allow_html=True)
if st.button("🔄 Refresh Prices"):
    st.cache_data.clear()
    st.rerun()
st.write("")
left, right = st.columns([1, 1])
with left:
    st.markdown("### 📈 Live Chart")
    tv_symbol = MCX_TV.get(symbol.upper(), symbol)
    st.markdown(f"**MCX Live : {tv_symbol}**")
    st.line_chart(df["Close"].tail(100))
    

with right:
    st.markdown(f"### 🧠 Signal - {mode}")
    score = 0
    if price > vwap: score += 1
    else: score -= 1
    if price > sma9: score += 1
    else: score -= 1
    if sma9 > sma15: score += 1
    else: score -= 1
    if sma15 > sma50: score += 1
    else: score -= 1
    if macd > macd_sig: score += 1
    else: score -= 1
    if rsi > 50: score += 1
    else: score -= 1
    is_index = symbol in ["NIFTY", "BANKNIFTY", "FINNIFTY", "SENSEX"]
    # Target / Stoploss - % me, isliye har Stock / Coin pe sahi
    if score >= 2:
        entry = price
        tgt1 = entry * (1 + tgt1_pct/100); tgt2 = entry * (1 + tgt2_pct/100); sl = entry * (1 - sl_pct/100)
        profit_rs = abs(tgt1 - entry) * 75
        loss_rs = abs(entry - (entry * (1 - sl_pct/100))) * 75
        st.write(f"💰 Profit: ₹{profit_rs:.0f} / Lot")
        st.write(f"🔻 Loss: ₹{loss_rs:.0f} / Lot")
        if is_index and "Scalping" in mode: txt = "CE LO 🚀"
        elif is_index and "Long" not in mode: txt = "CE LO 🚀"
        elif "Long" in mode: txt = "🟢 BUY / INVEST KARO - Lambi Race ka Ghoda"
        else: txt = "🟢 BUY KARO 🚀 - Upar Jayega"
        st.markdown(f"<div class='buy-box'>{txt}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='target-box'>🎯 <b>ENTRY:</b> {entry:.4f}<br>✅ <b>TARGET 1 ({tgt1_pct}%):</b> {tgt1:.4f}<br>✅ <b>TARGET 2 ({tgt2_pct}%):</b> {tgt2:.4f}<br>🛑 <b>STOPLOSS ({sl_pct}%):</b> {sl:.4f}<br><br>👉 <b>Kab Buy?</b> Abhi ya thoda neeche aane pe. <b>Kab Sell?</b> Target 1 pe aadha becho, Target 2 pe baaki.</div>", unsafe_allow_html=True)
    elif score <= -2:
        entry = price
        tgt1 = entry * (1 - tgt1_pct/100); tgt2 = entry * (1 - tgt2_pct/100); sl = entry * (1 + sl_pct/100)
        profit_rs = abs(tgt1 - entry) * 75
        loss_rs = abs(entry - (entry * (1 - sl_pct/100))) * 75
        st.write(f"💰 Profit: ₹{profit_rs:.0f} / Lot")
        st.write(f"🔻 Loss: ₹{loss_rs:.0f} / Lot")
        if is_index and "Long" not in mode: txt = "PE LO 🔴"
        elif "Long" in mode: txt = "🔴 ABHI MAT LO - Neeche aane do, phir lena"
        else: txt = "🔴 SELL / AVOID KARO - Neeche Jayega"
        st.markdown(f"<div class='sell-box'>{txt}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='target-box'>🛑 <b>SELL / WAIT Price:</b> {entry:.4f}<br>🎯 <b>Neeche Target 1 ({tgt1_pct}%):</b> {tgt1:.4f}<br>🎯 <b>Neeche Target 2 ({tgt2_pct}%):</b> {tgt2:.4f}<br>✅ <b>Stoploss ({sl_pct}% Upar):</b> {sl:.4f}<br><br>👉 <b>Long Term walo ke liye:</b> Abhi mat lo, {tgt1:.4f} ke paas aane pe lena.</div>", unsafe_allow_html=True)
    else:
        st.markdown("<div class='wait-box'>⏸ WAIT - Abhi Trade Mat Lo</div>", unsafe_allow_html=True)
        st.warning("Signal clear nahi hai. Paise bachana bhi jeetna hai. Thoda wait karo.")

st.caption("⚠️ Mai SEBI Registered Advisor Nahi Hu. Ye App Sirf Education Ke Liye Hai, Investment Advice Nahi Hai. Trade Apne Risk Pe Karo, Apni Research Khud Karo.")
st.markdown("### 📊 Backtesting - Pichla Record")

if len(df) > 30:
    wins = 0
    total = 0
    for i in range(30, len(df)-5):
        if 32 <df['RSI'].iloc[i] < 55:
            total += 1
            if df['Close'].iloc[i+5] > df['Close'].iloc[i]:
                wins += 1
    if total > 0:
        win_rate = (wins/total)*100
        st.metric("Pichle Signal Kitni Baar Sahi Hue", f"{wins}/{total} - {win_rate:.0f}%")
        if win_rate >= 60:
            st.success(f"Strong Signal - Pichli baar {win_rate:.0f}% Baar Sahi hua!")
        else:
            st.warning(f"Kamzor Signal - Pichli baar Sirf {win_rate:.0f}% Baar Sahi hua!")
    else:
        st.info("Pichle 30 Din me Is Jaisa Signal Bana hi Nahi!")
