from flask import Flask, request, jsonify, send_from_directory
import os
from predict import predict_rating_model

app = Flask(__name__, static_folder='../frontend', static_url_path='')

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    if not data or 'review' not in data:
        return jsonify({'error': 'No review text provided'}), 400
    
    review_text = data['review']
    helpfulness = data.get('helpfulness', 0)
    
    try:
        rating = predict_rating_model(review_text, helpfulness)
        
        # Verdict mappings
        verdict_map = {
            1: "Highly dissatisfied feedback. Model identifies critical negative indicators.",
            2: "Slightly negative or sizing-related complaint found in description.",
            3: "Neutral evaluation. Review features both basic critiques and standard highlights.",
            4: "Highly positive feedback with some general observations.",
            5: "Outstanding recommendation. Reviewer praises the purchase enthusiastically."
        }
        
        return jsonify({
            'rating': rating,
            'verdict': verdict_map[rating]
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
