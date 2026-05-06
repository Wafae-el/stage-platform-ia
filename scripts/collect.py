
import pandas as pd
import numpy as np
import os
from faker import Faker
import random

fake = Faker('fr_FR')
Faker.seed(42)

def collect_data(n_entries=700):
    data = []
    sujets_possibles = [
        "Développement d'une application web en React", 
        "Optimisation de la base de données MySQL",
        "Mise en place d'un pipeline CI/CD",
        "Analyse de données avec Python",
        "Stage", "Rien", "Support technique", "Marketing digital"
    ]
    
    for i in range(n_entries):
    
        sujet = random.choice(sujets_possibles) if random.random() > 0.1 else ""
        duree = random.randint(30, 180) if random.random() > 0.05 else -10 # Erreur de durée
        
        data.append({
            'student_id': 1000 + i,
            'nom_etudiant': fake.name(),
            'entreprise': fake.company(),
            'sujet_stage': sujet,
            'date_debut': fake.date_between(start_date='-1y', end_date='today'),
            'duree_jours': duree,
            'label': random.choice(['VALIDE', 'REFUSE', 'EN_ATTENTE']) # Pour la classification
        })
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    print("Début de la collecte...")
    df = collect_data(700)
    
    
    os.makedirs('data/raw', exist_ok=True)
    
    
    df.to_csv('data/raw/stages_raw.csv', index=False, encoding='utf-8')
    print(f"Collecte terminée : {len(df)} lignes enregistrées dans data/raw/stages_raw.csv")