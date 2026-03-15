"""
trend_analyzer.py
-----------------
This module simulates market trend analysis for the trading copilot.
In a real-world scenario, this module would connect to an API (like Binance API)
to get live market data and calculate indicators (e.g., moving averages). 
For now, it randomly returns a trend to demonstrate the dashboard functionality.
"""

import random

def get_market_trend(asset):
    """
    Simulates fetching the current market trend for a given asset.
    
    Args:
        asset (str): The trading pair (e.g., 'BTC/USDT').
        
    Returns:
        str: The simulated market trend ('Bullish', 'Bearish', or 'Sideways').
    """
    trends = ["Bullish", "Bearish", "Sideways"]
    
    # We pass the asset argument for future expansion 
    # (e.g., getting the actual trend for this specific asset).
    # For now, we just pick a random trend.
    current_trend = random.choice(trends)
    
    return current_trend

def get_market_sentiment(asset):
    """
    Simulates fetching market sentiment percentages for an asset.
    
    Args:
        asset (str): The trading pair (e.g., 'BTC/USDT').
        
    Returns:
        tuple: (bullish_percent, bearish_percent)
    """
    bullish_percent = random.randint(30, 80)
    bearish_percent = 100 - bullish_percent
    
    return bullish_percent, bearish_percent
