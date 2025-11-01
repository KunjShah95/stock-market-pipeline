# Stock Market Analysis Pipeline

A comprehensive Streamlit-based application for analyzing Indian stock market data, specifically NIFTY50 stocks. This pipeline provides data cleaning, technical indicators calculation, interactive visualizations, and export functionalities.

## Features

- **Data Loading & Cleaning**: Automatically loads and cleans stock data from CSV files
- **Technical Indicators**: Calculates SMA, RSI, MACD, and volatility metrics
- **Interactive Visualizations**:
  - Price trends with moving averages
  - Daily returns distribution
  - Volatility trends
  - Correlation matrices
  - RSI and MACD charts
- **Filtering Options**:
  - Select specific stocks
  - Date range filtering
  - Multi-stock comparison
- **Export Functionality**: Download filtered data and industry-segregated data as CSV
- **Industry Analysis**: Data segregated by industry sectors

## Installation

1. Clone or download this repository
2. Navigate to the project directory
3. Create a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

4. Activate the virtual environment:
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Data

The application uses stock data stored in the `data/` directory:

- `NIFTY50_all.csv`: Combined historical data for all NIFTY50 stocks
- Individual CSV files for each stock (e.g., `RELIANCE.csv`, `TCS.csv`, etc.)
- `stock_metadata.csv`: Company information including industry classification

### Data Sources

- Historical stock prices from NSE/BSE
- Company metadata with industry sectors

## Usage

1. Ensure all data files are present in the `data/` directory
2. Run the Streamlit application:

   ```bash
   streamlit run app.py
   ```

3. Open your browser to the provided local URL (usually http://localhost:8501)
4. Use the sidebar to:
   - Select a stock symbol
   - Choose date range
   - Optionally select stocks for comparison
5. Explore the various charts and metrics
6. Download data using the export buttons

## Requirements

- Python 3.7+
- Streamlit
- Pandas
- Matplotlib
- Seaborn

See `requirements.txt` for exact versions.

## Project Structure

```bash
stock-market-pipeline/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── main.ipynb            # Jupyter notebook for initial EDA
├── README.md             # This file
│
└── data/
    ├── NIFTY50_all.csv   # Combined stock data
    ├── stock_metadata.csv # Company metadata
    └── [individual stock CSVs]
```

## Technical Indicators

- **SMA (Simple Moving Average)**: 20-day and 50-day
- **RSI (Relative Strength Index)**: 14-day period
- **MACD (Moving Average Convergence Divergence)**: With signal line
- **Volatility**: 20-day rolling standard deviation of returns

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open-source. Please check the license file for details.

## Disclaimer

This application is for educational and informational purposes only. It should not be considered as financial advice. Always do your own research and consult with financial professionals before making investment decisions.</content>
