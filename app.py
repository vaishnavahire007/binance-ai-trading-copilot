from flask import Flask, render_template, request
from risk_engine import calculate_risk
from trend_analyzer import get_market_trend, get_market_sentiment
from decision_engine import generate_decision

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Retrieve form data
        asset = request.form.get('asset')
        entry_price = float(request.form.get('entry_price'))
        leverage = int(request.form.get('leverage'))
        position_size = float(request.form.get('position_size'))

        # Calculate risk using our separate risk engine module
        risk_level, warning, advice, risk_class = calculate_risk(leverage, position_size)

        # Get simulated market trend
        market_trend = get_market_trend(asset)
        
        # Get simulated market sentiment
        bullish_pct, bearish_pct = get_market_sentiment(asset)

        # Generate AI Final Decision
        ai_decision, confidence_level, decision_class = generate_decision(risk_level, market_trend)

        # Pass data to the result page
        return render_template('result.html', 
                               asset=asset, 
                               entry_price=entry_price, 
                               leverage=leverage, 
                               position_size=position_size,
                               risk_level=risk_level,
                               warning=warning,
                               advice=advice,
                               risk_class=risk_class,
                               market_trend=market_trend,
                               ai_decision=ai_decision,
                               confidence_level=confidence_level,
                               decision_class=decision_class,
                               bullish_pct=bullish_pct,
                               bearish_pct=bearish_pct)
    
    # Show the initial form on GET request
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
