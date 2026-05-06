import joblib
import time

def load_model():
    """Charge le modèle et le vectoriseur depuis le dossier models"""
    try:
        model = joblib.load("models/model.pkl")
        vectorizer = joblib.load("models/vectorizer.pkl")
        return {"model": model, "vectorizer": vectorizer}
    except Exception as e:
        print(f"Erreur de chargement : {e}")
        return None

def predict_single(model_dict, text: str):
    start_time = time.time()
    
    
    vec_text = model_dict["vectorizer"].transform([text])
    prediction = model_dict["model"].predict(vec_text)[0]
    
   
    probs = model_dict["model"].predict_proba(vec_text)
    confidence = float(max(probs[0]))
    
    end_time = time.time()
    return {
        "prediction": prediction,
        "confidence": round(confidence, 2),
        "processing_time_ms": round((end_time - start_time) * 1000, 2)
    }