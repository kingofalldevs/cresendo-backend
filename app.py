from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

@app.route('/api/stats', methods=['POST'])
def get_stats():
    data = request.json
    birth_date_str = data.get('birthDate')
    
    if not birth_date_str:
        return jsonify({'error': 'No birth date provided'}), 400
    
    try:
        birth_date = datetime.strptime(birth_date_str, '%Y-%m-%d')
        today = datetime.now()
        
        # Calculate precise age in years
        age_in_days = (today - birth_date).days
        age_in_years = age_in_days / 365.25
        
        # Calculate percentage of life lived (out of 70 years)
        percentage_of_life = (age_in_years / 70) * 100
        
        # Check if they are past the apex
        is_past_apex = age_in_years > 35
        
        return jsonify({
            'age': round(age_in_years, 2),
            'percentage': round(percentage_of_life, 2),
            'isPastApex': is_past_apex,
            'yearsLeft': round(70 - age_in_years, 2)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5001)
