import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📈 Trading App")

symbol = st.text_input("Symbol likho (jaise AAPL, RELIANCE)", "AAPL").upper()

if st.button("Data Dikhao"):
    try:
        url = f"https://stooq.com/q/d/l/?s={symbol.lower()}.us&i=d"
        df = pd.read_csv(url)
        df['Date'] = pd.to_datetime(df['Date'])
        st.dataframe(df.tail(20))
        fig = px.line(df, x='Date', y='Close', title=f"{symbol} - Close Price")
        st.plotly_chart(fig)
    except Exception as e:
        st.error(f"Data nahi mila: {e} - Symbol sahi likho")
