import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('stopwords')
nltk.download('punkt')

class DataPreprocessor:
    def __init__(self):
        self.stopwords = set(stopwords.words('Arabic'))
        
    def remove_html_tags(self , text):
        """ Removing HTML Tag from a string """
        return re.sub(r'<[^>]+>', '', str(text)).strip()
    def preprocess_arabic_text(self, text):
        if not isinstance(text, str):
            return ""
        text = re.sub(r'[\u064B-\u065F]', '', text)       # diacritics
        text = re.sub(r'[آأإ]', 'ا', text)                # Alif normalization
        text = re.sub(r'[ة]', 'ه', text)                  # Taa marbuta
        text = re.sub(r'[^\w\s]', '', text)               # punctuation
        tokens = word_tokenize(text)
        tokens = [word for word in tokens if word not in self.stopwords]
        return ' '.join(tokens)
    
    def clean_text(self, text):
        """Remove HTML tags and preprocess Arabic text."""
        text = self.remove_html_tags(text)
        text = self.preprocess_arabic_text(text)
        return text
