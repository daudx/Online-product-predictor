import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# Dynamic NLTK download to ensure availability
nltk.download('stopwords', quiet=True)
stemmer = PorterStemmer()
stop_words = set(stopwords.words('english'))

def clean_text(text):
    text = str(text).lower()                          # lowercase
    text = re.sub(r'<.*?>', '', text)                 # remove HTML tags
    text = re.sub(r'[^a-z\s]', '', text)              # remove punctuation/numbers
    words = text.split()
    words = [stemmer.stem(w) for w in words if w not in stop_words and len(w) > 2]
    return ' '.join(words)
