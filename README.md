# Online Product Rating Prediction

This project is a complete end-to-end Big Data Analytics pipeline designed to predict customer product ratings (1–5 stars) from textual reviews using Natural Language Processing (NLP), Machine Learning (ML), and Deep Learning (DL) models.

---

## 1. Project Architecture

The project directory is structured as follows:

```
Online_Product_Rating_Prediction/
│
├── backend/
│   ├── app.py                     # Flask backend server API
│   ├── rating_prediction.ipynb    # Jupyter Notebook model training pipeline
│   ├── preprocessing.py           # Text preprocessing helper module (NLTK)
│   ├── predict.py                 # Prediction logic and model loading
│   ├── requirements.txt           # Package dependencies
│   │
│   ├── dataset/
│   │   └── Womens_Clothing_Reviews.csv # Kaggle review dataset
│   │
│   ├── models/
│   │   ├── best_ml_model_KNN.pkl   # Saved K-Nearest Neighbors model binary
│   │   ├── tfidf_vectorizer.pkl    # Saved TF-IDF vectorizer parameters
│   │   └── lstm_rating_model.h5    # Saved Keras LSTM model
│   │
│   └── visualizations/            # Saved statistical evaluation charts
│       ├── rating_distribution.png
│       ├── review_length_histogram.png
│       ├── wordcloud_positive.png
│       ├── wordcloud_negative.png
│       ├── confusion_matrix.png
│       ├── model_comparison.png
│       └── lstm_training_curves.png
│
├── frontend/
│   ├── index.html                 # Responsive dashboard HTML interface
│   ├── style.css                  # Custom styling
│   └── script.js                  # Frontend fetch requests & dynamic UI logic
│
├── report/
│   └── Final_Report.docx          # Academic Word document summary report
│
└── README.md                      # Project setup & information (This file)
```

---

## 2. System Workflow

1. **Dataset Collection**: E-commerce customer reviews loaded dynamically.
2. **NLTK Preprocessing**: Regex tag stripping, lowercase conversion, non-alpha clean-up, NLTK stopwords filtering, and NLTK Porter Stemming.
3. **Feature Engineering**: Extra columns (`review_length` and `helpfulness_ratio`) compiled and combined with sparse TF-IDF text features.
4. **Model Training & Comparison**: 5 traditional ML models + 1 Deep Learning LSTM.
5. **Model Export**: Best-performing models saved to binaries (`best_ml_model_KNN.pkl`, `lstm_rating_model.h5`).
6. **API Service**: Flask server endpoints (`/predict`) established.
7. **Frontend Dashboard**: Visual layout showing metrics, preprocessing checklist, results comparison chart, and live prediction sandbox.

---

## 3. Installation & Getting Started (Windows)

### Prerequisites
Make sure **Python 3.11** is installed on your Windows machine.

First, open your Windows PowerShell or Command Prompt, and navigate to the `backend` folder:
```powershell
cd backend
```

Create a Python 3.11 virtual environment, activate it, and install the dependencies:
```powershell
# Create the virtual environment using Python 3.11
py -3.11 -m venv .venv

# Activate the virtual environment
# For Windows PowerShell:
.\.venv\Scripts\Activate.ps1

# For Windows Command Prompt (CMD):
.\.venv\Scripts\activate.bat

# Install the dependencies from the requirements file
pip install -r requirements.txt
```

### Running the Project (Integrated Backend & Frontend)

This project is configured as a fully integrated web application:
*   The **Flask backend** hosts the predictive models and processes inference requests.
*   The **Frontend dashboard** is hosted statically by Flask, loading directly from the `frontend/` folder.

To start the application:

1. Ensure you are in the `backend` folder and the virtual environment is activated:
   ```powershell
   # If not already activated:
   .\.venv\Scripts\Activate.ps1
   ```
2. Start the Flask application server:
   ```powershell
   python app.py
   ```
3. Open your web browser and navigate to:
   ```
   http://localhost:5000
   ```
   The Flask server will serve the `frontend/index.html` dashboard. When you enter a review and click "Compute Rating Prediction", the frontend dynamically sends a background `fetch()` request back to the Flask API `/predict` endpoint to execute the model and display the predicted stars.

---

## 4. Experimental Results

The models achieved the following accuracy and F1 scores on the stratified test set:

| Model | Accuracy | F1-Score | Status |
| :--- | :--- | :--- | :--- |
| **K-Nearest Neighbors (KNN, K=5)** | **0.5763** | **0.5732** | **Best balanced F1-Score** |
| Linear SVM (LinearSVC) | 0.6131 | 0.5303 | High Bias |
| Logistic Regression | 0.6112 | 0.5273 | Stable Linear |
| Decision Tree | 0.6019 | 0.4967 | Fast Overfit |
| Naive Bayes (MultinomialNB) | 0.6012 | 0.4891 | Baseline |
| LSTM (Deep Learning) | 0.3925 | 0.2213 | Under-trained |

*Note: KNN was selected as the final deployed model in Flask due to F1-Score class balance.*
