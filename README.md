

#  StagePlatform IA — Système Intelligent de Gestion de Stages
**Auteure :** Wafae El Kari  
**Projet :** Plateforme Fullstack avec Scoring NLP, Recherche Sémantique et Assistant RAG.



##  1. Présentation du Projet
Ce projet transforme une plateforme de gestion de stages classique en un écosystème intelligent. L'objectif est d'automatiser la validation des dossiers et d'assister les étudiants grâce à trois piliers IA :
1.  **Scoring Prédictif :** Classification automatique des sujets de stage (Valide/Refusé).
2.  **Recherche Sémantique :** Indexation vectorielle via Redis Stack pour trouver des informations par sens.
3.  **Assistant RAG (Retrieval Augmented Generation) :** Un expert capable de répondre aux questions sur le règlement intérieur en consultant une base documentaire dédiée.



##  2. Architecture Technique
L'application repose sur une architecture moderne en micro-services conteneurisés :
- **Frontend :** React.js (Interface sombre, gestion d'états asynchrones).
- **Backend Métier :** Node.js & Express (Gestion des utilisateurs et MySQL).
- **API IA (Backend) :** FastAPI (Python 3.11) pour l'inférence et le RAG.
- **Bases de Données :** 
    - **MySQL :** Stockage des données relationnelles.
    - **Redis Stack Cloud :** Base vectorielle avec algorithme **HNSW** pour la recherche sémantique.
- **Modèles LLM :** HuggingFace (Flan-T5, SentenceTransformers).

---

## 3. Structure du Projet (Conformité Devoir 8)
```text
stage_ia_pipeline/
├── api/                # Cœur IA (FastAPI)
│   ├── Dockerfile      # Build multi-stage
│   ├── main.py         # Point d'entrée & Lifespan
│   ├── routes.py       # Endpoints (Predict, Search, RAG)
│   ├── rag/            # Pipeline RAG (Ingest, Retrieval, Generation)
│   ├── documents/      # Base documentaire (.txt, .pdf)
│   └── requirements.txt
├── frontend/           # Interface React
│   ├── Dockerfile      # Conteneurisation Node
│   └── src/            # Composants (AIAssistant.jsx)
├── tests/              # Tests automatisés
│   ├── conftest.py     # Fixtures Pytest
│   ├── test_health.py  # Tests de santé API
│   ├── test_chat.py    # Tests du flux RAG
│   └── data/           # Fichiers de test
├── models/             # Exports (model.pkl, model.pt, saved_model/)
├── docker-compose.yml  # Orchestrateur global
└── run_tests.sh        # Script d'automatisation des tests
```



##  4. Instructions de Lancement

### A. Option Docker (Recommandée)
Lancez l'intégralité de l'écosystème en une seule commande :
```bash
docker compose up --build
```
*Accès :* Frontend (3000), API IA (8000), RedisInsight (8001).

### B. Option Manuelle (Étape par étape)

#### 1. API IA (FastAPI)
```bash
cd api
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

#### 2. Frontend (React)
```bash
cd frontend
npm install
npm start
```



##  5. Tests Automatisés
Le projet inclut une suite de tests validant la robustesse de l'IA et de l'API.

**Exécution via le script automatisé :**
```bash
chmod +x run_tests.sh
./run_tests.sh
```

**Exécution manuelle (Pytest) :**
```bash
pytest -v tests/
```



##  6. Détail des Fonctionnalités IA (Devoirs 1 à 7)

###  Pipeline de Données & Scoring (Devoirs 2, 3, 4)
- **Données :** 700 entrées synthétiques générées avec `Faker` pour respecter le RGPD.
- **Modèle :** SVM/Random Forest exporté en multi-format (`.pkl`, `.pt`, `saved_model`).
- **Endpoint :** `POST /predict` retournant la conformité et l'indice de fiabilité.

###  Assistant RAG (Devoir 6)
- **Ingestion :** Découpage en morceaux (chunks de 512) et indexation FAISS.
- **Génération :** Utilisation de l'API Inference de HuggingFace pour des réponses précises basées sur les documents de l'ESITH.

###  Recherche Sémantique (Devoir 7)
- **Base Vectorielle :** Redis Stack Cloud.
- **Algorithme :** HNSW pour une recherche par similarité cosinus.
- **Modèle :** `all-MiniLM-L6-v2` (384 dimensions).



##  7. Variables d'Environnement Requises
Créez un fichier `.env` à la racine :
- `HF_TOKEN` : Clé API HuggingFace.
- `REDIS_HOST` : Adresse de votre instance Redis Stack.
- `REDIS_PASSWORD` : Mot de passe Redis Cloud.

"# stage-platform-ia" 
