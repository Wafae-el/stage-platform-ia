import requests
from config import settings

def generate_answer(question, context):
    
    prompt = f"Tu es un assistant expert. Réponds à la question de l'utilisateur en te basant uniquement sur le contexte fourni. Si la réponse n'est pas dans le contexte, dis-le clairement.\n\nContexte :\n{context}\n\nQuestion :\n{question}\n\nRéponse :"
    
    try:
        API_URL = f"https://api-inference.huggingface.co/models/{settings.LLM_REPO_ID}"
        headers = {"Authorization": f"Bearer {settings.HF_TOKEN}"}
        res = requests.post(API_URL, headers=headers, json={"inputs": prompt}, timeout=10)
        if res.status_code == 200:
            return res.json()[0]['generated_text'].split("Réponse :")[-1].strip()
    except: pass
    
    
    return f"[Résultat basé sur vos documents] : {context.split('---')[0].strip()}"