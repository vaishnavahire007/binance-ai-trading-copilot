# Binance AI Trading Copilot

The **Binance AI Trading Copilot** is a Python-based web application designed to help crypto traders understand and manage the risks of leveraged trades before executing them.

By inputting basic trade details (Asset, Entry Price, Leverage, Position Size), the AI engine evaluates the combination of margin risk and market trends to generate simple, actionable advice.

---

## Features

- **Leverage Risk Evaluation**: Automatically calculates extreme, high, moderate, or low risk based on the requested leverage multiplier.
- **Market Trend Analysis**: Simulates current market conditions (Bullish, Bearish, Sideways) to provide contextual advice.
- **Sentiment Indicator**: Visualizes the current bullish vs. bearish market sentiment percentage.
- **AI Decision Engine**: Combines your risk profile and market data to output a final trade recommendation (e.g., Safe Long, Avoid Trade, Reduce Leverage).
- **Crypto-Themed Dashboard**: A modern, dark-mode responsive UI inspired by Binance, featuring dynamic color coding for safety indicators.

---

## Tech Stack

- **Backend**: Python, Flask
- **Frontend**: HTML5, Vanilla CSS3 (Custom Grid layout & properties)
- **Architecture**: Modular Python design (`risk_engine.py`, `trend_analyzer.py`, `decision_engine.py`)

---

## How to Run the App

### 1. Prerequisites
Ensure you have Python installed on your computer. You also need the `flask` library.
To install Flask, run this command in your terminal:
```bash
pip install flask
```

### 2. Start the Server
Navigate to the project directory containing `app.py` and run:
```bash
python app.py
```

### 3. Open the Dashboard
Once the server is running, the terminal will display a local address (usually `http://127.0.0.1:5000/`). Open this link in your web browser to start analyzing trades!

---

*Disclaimer: This is Version 1 of the application using simulated market data. It does not connect to live exchanges yet and is for educational/demonstration purposes only.*
