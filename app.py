"""
Stock Market Analysis Pipeline.

This module provides a Streamlit-based application for analyzing stock market data,
including loading data, calculating technical indicators, and visualizing trends.
"""

import os
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set page config
st.set_page_config(page_title="Stock Market Analysis Pipeline", layout="wide")


# Load and clean data
@st.cache_data
def load_data():
    """
    Load and clean the stock market data from CSV.

    Returns:
        pd.DataFrame: Cleaned DataFrame with stock data.
    """
    data_path = os.path.join("data", "NIFTY50_all.csv")
    metadata_path = os.path.join("data", "stock_metadata.csv")
    try:
        df = pd.read_csv(data_path)
        df["Date"] = pd.to_datetime(df["Date"])
        df = df.sort_values(["Date", "Symbol"])
        # Clean data
        df.ffill(inplace=True)

        # Load metadata and merge industry
        metadata = pd.read_csv(metadata_path)
        df = df.merge(metadata[["Symbol", "Industry"]], on="Symbol", how="left")

        return df
    except FileNotFoundError:
        st.error(
            "Data file not found. Please ensure 'NIFTY50_all.csv' and 'stock_metadata.csv' exist in the data folder."
        )
        return pd.DataFrame()


# Calculate indicators
def calculate_indicators(df):
    """
    Calculate technical indicators for the stock data.

    Args:
        df (pd.DataFrame): Input DataFrame with stock data.

    Returns:
        pd.DataFrame: DataFrame with added indicator columns.
    """
    df = df.copy()
    df["SMA_20"] = df.groupby("Symbol")["Close"].transform(
        lambda x: x.rolling(window=20).mean()
    )
    df["SMA_50"] = df.groupby("Symbol")["Close"].transform(
        lambda x: x.rolling(window=50).mean()
    )
    df["Daily_Return"] = df.groupby("Symbol")["Close"].pct_change()
    df["Volatility"] = df.groupby("Symbol")["Daily_Return"].transform(
        lambda x: x.rolling(window=20).std()
    )

    # RSI
    def calculate_rsi(series, period=14):
        delta = series.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi

    df["RSI"] = df.groupby("Symbol")["Close"].transform(calculate_rsi)
    # MACD
    df["EMA_12"] = df.groupby("Symbol")["Close"].transform(
        lambda x: x.ewm(span=12).mean()
    )
    df["EMA_26"] = df.groupby("Symbol")["Close"].transform(
        lambda x: x.ewm(span=26).mean()
    )
    df["MACD"] = df["EMA_12"] - df["EMA_26"]
    df["Signal_Line"] = df.groupby("Symbol")["MACD"].transform(
        lambda x: x.ewm(span=9).mean()
    )
    return df


data = load_data()
data = calculate_indicators(data)

# Streamlit app
st.title("Stock Market Analysis Pipeline")

# Sidebar filters
st.sidebar.header("Filters")

# Symbol selection
symbols = sorted(data["Symbol"].unique())
selected_symbol = st.sidebar.selectbox("Select Stock Symbol", symbols)

# Date range
min_date = data["Date"].min().date()
max_date = data["Date"].max().date()
start_date = st.sidebar.date_input("Start Date", min_date)
end_date = st.sidebar.date_input("End Date", max_date)

# Compare Stocks
st.sidebar.header("Compare Stocks")
selected_stocks = st.sidebar.multiselect(
    "Select Stocks to Compare", symbols, default=[]
)

# Filter data
filtered_data = data[
    (data["Symbol"] == selected_symbol)
    & (data["Date"].dt.date >= start_date)
    & (data["Date"].dt.date <= end_date)
].copy()

# Display filtered data
st.subheader(f"Data for {selected_symbol} from {start_date} to {end_date}")
st.dataframe(filtered_data.tail(10))

# Key metrics
if not filtered_data.empty:
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Latest Close", f"₹{filtered_data['Close'].iloc[-1]:.2f}")
    with col2:
        st.metric("Average Volume", f"{filtered_data['Volume'].mean():.0f}")
    with col3:
        st.metric("Max High", f"₹{filtered_data['High'].max():.2f}")
    with col4:
        st.metric("Min Low", f"₹{filtered_data['Low'].min():.2f}")
else:
    st.warning("No data available for the selected filters.")

# Price trend visualization
st.subheader("Price Trends with Indicators")
fig, ax = plt.subplots(figsize=(12, 6))
sns.lineplot(data=filtered_data, x="Date", y="Close", label="Close Price", ax=ax)
sns.lineplot(data=filtered_data, x="Date", y="SMA_20", label="SMA 20", ax=ax)
sns.lineplot(data=filtered_data, x="Date", y="SMA_50", label="SMA 50", ax=ax)
ax.set_title(f"{selected_symbol} Price Trend with Moving Averages")
ax.set_xlabel("Date")
ax.set_ylabel("Price (₹)")
ax.legend()
plt.xticks(rotation=45)
st.pyplot(fig)

# Returns distribution
st.subheader("Daily Returns Distribution")
fig2, ax2 = plt.subplots(figsize=(8, 5))
sns.histplot(filtered_data["Daily_Return"].dropna(), bins=50, kde=True, ax=ax2)
ax2.set_title(f"{selected_symbol} Daily Returns Distribution")
ax2.set_xlabel("Daily Return")
ax2.set_ylabel("Frequency")
st.pyplot(fig2)

# determines  the Volatility trend
st.subheader("Volatility Trend")
fig3, ax3 = plt.subplots(figsize=(12, 4))
sns.lineplot(data=filtered_data, x="Date", y="Volatility", ax=ax3)
ax3.set_title(f"{selected_symbol} 20-Day Rolling Volatility")
ax3.set_xlabel("Date")
ax3.set_ylabel("Volatility")
plt.xticks(rotation=45)
st.pyplot(fig3)

# Correlation heatmap
st.subheader("Correlation Matrix")
numeric_cols = [
    "Prev Close",
    "Open",
    "High",
    "Low",
    "Last",
    "Close",
    "VWAP",
    "Volume",
    "SMA_20",
    "SMA_50",
    "Daily_Return",
]
corr_data = filtered_data[numeric_cols].corr()
fig4, ax4 = plt.subplots(figsize=(10, 8))
sns.heatmap(corr_data, annot=True, fmt=".2f", cmap="coolwarm", ax=ax4)
ax4.set_title(f"{selected_symbol} Correlation Matrix")
st.pyplot(fig4)

# Additional Indicators
st.subheader("Technical Indicators")
col1, col2 = st.columns(2)
with col1:
    fig5, ax5 = plt.subplots(figsize=(10, 5))
    sns.lineplot(data=filtered_data, x="Date", y="RSI", ax=ax5)
    ax5.axhline(70, color="red", linestyle="--", label="Overbought")
    ax5.axhline(30, color="green", linestyle="--", label="Oversold")
    ax5.set_title(f"{selected_symbol} RSI (14)")
    ax5.set_xlabel("Date")
    ax5.set_ylabel("RSI")
    ax5.legend()
    plt.xticks(rotation=45)
    st.pyplot(fig5)

with col2:
    fig6, ax6 = plt.subplots(figsize=(10, 5))
    sns.lineplot(data=filtered_data, x="Date", y="MACD", label="MACD", ax=ax6)
    sns.lineplot(
        data=filtered_data, x="Date", y="Signal_Line", label="Signal Line", ax=ax6
    )
    ax6.set_title(f"{selected_symbol} MACD")
    ax6.set_xlabel("Date")
    ax6.set_ylabel("MACD")
    ax6.legend()
    plt.xticks(rotation=45)
    st.pyplot(fig6)

# Export data
st.subheader("Export Data")
csv = filtered_data.to_csv(index=False)
st.download_button(
    label="Download Filtered Data as CSV",
    data=csv,
    file_name=f"{selected_symbol}_{start_date}_{end_date}.csv",
    mime="text/csv",
)

# Industry segregated data
industry_data = data[
    (data["Date"].dt.date >= start_date) & (data["Date"].dt.date <= end_date)
].copy()
if not industry_data.empty and "Industry" in industry_data.columns:
    csv_industry = industry_data.to_csv(index=False)
    st.download_button(
        label="Download Industry Segregated Data as CSV",
        data=csv_industry,
        file_name=f"Industry_Segregated_{start_date}_{end_date}.csv",
        mime="text/csv",
    )