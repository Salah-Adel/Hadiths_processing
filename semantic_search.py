import re
import numpy as np
from rapidfuzz import process , fuzz
from data_preprocessing import DataPreprocessor

class Search :
    def __init__(self , df , 
                 text_column = 'SearchText' , processed_column = 'SearchText_processed' , preprocessor:DataPreprocessor = None):
        """
        df: DataFrame with original and processed text columns.
        embeddings_path: path to precomputed .npy embeddings (for corpus).
        """
        self.df =df.reset_index(drop = True)
        self.text_column = text_column
        self.processed_column = processed_column 
        self.preprocessor = preprocessor

    def find_similar_conversations(self ,user_input ,  threshold = 0.6 , top_n = 10 ):
        """
        Hybrid search: fuzzy + keyword.
        Returns list of original texts (max top_n).
        """
        if not isinstance (user_input , str) or not user_input.strip():
            return ['cannot search with eampty input.']
        clean_query = self.preprocessor.clean_text(user_input)
        
        # fuzz matching on original text --- 
        all_texts = self.df[self.text_column].tolist()
        fuzzy_matches = process.extract(
            clean_query , 
            all_texts , 
            limit = top_n , 
            scorer = fuzz.partial_ratio
        )
        fuzzy_results = [match[0] for match in fuzzy_matches if match[1]>70]
        
        
        # ---- Keyword search (simple substring) ----
        keyword_results = self.df[self.df[self.text_column].str.contains(clean_query, na=False, regex=False)][self.text_column].tolist()


        # Merge and deduplicate (preserve order of appearance)
        all_results = []
        for res in fuzzy_results + keyword_results:
            if res not in all_results:
                all_results.append(res)
            if len(all_results) >= top_n:
                break

        return all_results if all_results else ["No relevant Hadiths found."]