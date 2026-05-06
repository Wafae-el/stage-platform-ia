
import pandas as pd
import os
import re

def preprocess_data():
    
    df = pd.read_csv('data/raw/stages_raw.csv', encoding='utf-8')
    initial_shape = df.shape[0]

    
    df = df.drop_duplicates(subset=['student_id', 'sujet_stage'])
    print(f"Doublons supprimés : {initial_shape - df.shape[0]}")

    
    df['sujet_stage'] = df['sujet_stage'].fillna("Non renseigné")

   
    def clean_text(text):
        text = str(text).lower() 
        text = re.sub(r'[^\w\s]', '', text) 
        return text.strip()

    df['sujet_clean'] = df['sujet_stage'].apply(clean_text)

   
    df['longueur_sujet'] = df['sujet_clean'].apply(len)

    
    os.makedirs('data/processed', exist_ok=True)
    df.to_csv('data/processed/dataset.csv', index=False, encoding='utf-8')
    print("Prétraitement terminé. Dataset prêt pour l'EDA dans data/processed/dataset.csv")

if __name__ == "__main__":
    preprocess_data()