import os

def test_ingest_documents_exist():
    """Vérifie si le dossier api/documents contient bien les fichiers texte"""
    doc_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'api', 'documents'))
    
    
    assert os.path.exists(doc_path), f"Le dossier {doc_path} est introuvable"
    
    #
    files = os.listdir(doc_path)
    assert len(files) >= 1, "Le dossier documents est vide"
    print(f"\n[INGEST TEST] {len(files)} documents détectés : PASS")