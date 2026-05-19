import os
import joblib
import numpy as np
from scipy import sparse
from preprocessing import clean_text

# Load model and vectorizer
MODELS_DIR = os.path.join(os.path.dirname(__file__), 'models')
knn_model = joblib.load(os.path.join(MODELS_DIR, 'best_ml_model_KNN.pkl'))
tfidf = joblib.load(os.path.join(MODELS_DIR, 'tfidf_vectorizer.pkl'))

def predict_rating_model(text, helpfulness_numerator=0):
    cleaned = clean_text(text)
    
    # TF-IDF Transform
    X_tfidf = tfidf.transform([cleaned])
    
    # Compute review length
    length = len(cleaned.split())
    
    # Compute helpfulness ratio
    helpfulness_ratio = helpfulness_numerator / (helpfulness_numerator + 1.0)
    
    # MinMax scaling approximations (length: max ~100, ratio: 0 to 1)
    scaled_length = min(length / 100.0, 1.0)
    scaled_ratio = helpfulness_ratio
    
    # Create combined feature vector
    extra = np.array([[scaled_length, scaled_ratio]])
    X_combined = sparse.hstack([X_tfidf, sparse.csr_matrix(extra)])
    
    # Predict rating (returns 0-indexed rating from 0 to 4)
    pred_label = int(knn_model.predict(X_combined)[0])
    
    # Convert back to 1-indexed (1 to 5 stars)
    rating = pred_label + 1
    return rating
