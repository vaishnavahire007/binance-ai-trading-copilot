"""
decision_engine.py
------------------
This module houses the AI decision engine. 
It analyzes the combination of the calculated risk level and the market trend 
to generate a final trading suggestion and confidence score.
"""

def generate_decision(risk_level, market_trend):
    """
    Generates a trade decision and confidence level based on risk and trend.
    
    Args:
        risk_level (str): Expected values: "Low Risk", "Moderate Risk", "High Risk", "Extreme Risk".
        market_trend (str): Expected values: "Bullish", "Bearish", "Sideways".
        
    Returns:
        tuple: (decision, confidence_level, decision_class)
    """
    
    # Initialize variables
    decision = ""
    confidence_level = "0%"
    decision_class = ""
    
    # --- Extreme Risk Scenarios ---
    if risk_level == "Extreme Risk":
        decision = "Avoid Trade"
        confidence_level = "99%"
        decision_class = "danger"
        
    # --- High Risk Scenarios ---
    elif risk_level == "High Risk":
        if market_trend == "Sideways":
            decision = "Reduce Leverage"
            confidence_level = "85%"
            decision_class = "warning"
        else: # Bullish or Bearish can still be highly risky due to volatility
            decision = "Wait for Confirmation"
            confidence_level = "75%"
            decision_class = "warning"
            
    # --- Moderate Risk Scenarios ---
    elif risk_level == "Moderate Risk":
        if market_trend == "Bullish":
            decision = "Safe Long"
            confidence_level = "80%"
            decision_class = "success"
        elif market_trend == "Bearish":
            decision = "Wait for Confirmation"
            confidence_level = "60%"
            decision_class = "neutral"
        else: # Sideways
            decision = "Reduce Leverage"
            confidence_level = "70%"
            decision_class = "warning"
            
    # --- Low Risk Scenarios ---
    elif risk_level == "Low Risk":
        if market_trend == "Bullish":
            decision = "Safe Long"
            confidence_level = "90%"
            decision_class = "success"
        elif market_trend == "Bearish":
            decision = "Wait for Confirmation"
            confidence_level = "65%"
            decision_class = "neutral"
        else: # Sideways
            decision = "Safe Long" # Could be safe for long-term accumulation
            confidence_level = "75%"
            decision_class = "success"
            
    # Fallback just in case
    if not decision:
        decision = "Data Inconclusive"
        confidence_level = "N/A"
        decision_class = "neutral"
        
    return decision, confidence_level, decision_class
