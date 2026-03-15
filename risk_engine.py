"""
risk_engine.py
--------------
This module contains the logic for calculating the risk of a trade.
By separating this from app.py, we keep our code clean, organized,
and easier to test or expand in the future!
"""

def calculate_risk(leverage, position_size):
    """
    Calculates the risk level based on the leverage selected by the user.
    
    Args:
        leverage (int): The leverage multiplier (e.g., 10 for 10x).
        position_size (float): The total position size. Can be used for more 
                               advanced risk management logic later.
        
    Returns:
        tuple: (risk_level, warning, advice, risk_class)
    """
    
    # Check the leverage and assign risk characteristics
    if leverage > 20:
        risk_level = "Extreme Risk"
        liquidation_warning = "High probability of quick liquidation. A small price drop will close your trade."
        advice = "Consider reducing leverage below 10x to manage your risk more safely."
        risk_class = "extreme"
        
    elif leverage >= 10: # Between 10 and 20
        risk_level = "High Risk"
        liquidation_warning = "Significant risk. Moderate market swings can cause liquidation."
        advice = "Ensure you have a strict stop-loss in place before executing the trade."
        risk_class = "high"
        
    elif leverage >= 5: # Between 5 and 10
        risk_level = "Moderate Risk"
        liquidation_warning = "Average risk level for margin trading."
        advice = "Monitor market volatility closely, set reasonable take-profit targets."
        risk_class = "moderate"
        
    else: # Less than 5
        risk_level = "Low Risk"
        liquidation_warning = "Relatively safe from sudden liquidation."
        advice = "Good setup for longer-term positions. Let the trade breathe."
        risk_class = "low"
        
    # Return all 4 values back to app.py
    return risk_level, liquidation_warning, advice, risk_class
