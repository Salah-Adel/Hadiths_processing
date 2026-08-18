import re
import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from data_preprocessing import DataPreprocessor

def load_and_preprocess_data(csv_path = 'D:\progect_instant\Hadeths_Project\Hadeths - Hadeths.csv'):
    """Load CSV, clean HTML, preprocess Arabic text, and return DataFrame."""
    
    df = pd.read_csv(csv_path)[['SearchText']]
    df.dropna(inplace=True)
    preprocessor = DataPreprocessor()
    df['SearchText'] = df['SearchText'].astype(str).apply(preprocessor.remove_html_tags)
    df['SearchText_processed'] = df['SearchText'].apply(preprocessor.preprocess_arabic_text)
    return df

