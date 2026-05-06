from fastapi import APIRouter, HTTPException, Request
from api.models import PredictRequest, PredictResponse, BatchRequest, BatchResponse
from api.inference import predict_single
import time

router = APIRouter()

@router.get("/")
def health_check(request: Request):
    return {
        "status": "ok",
        "version": "1.0.0",
        "model_loaded": request.app.state.model is not None
    }

@router.get("/model/info")
def get_info():
    return {
        "name": "Stage-Conformity-Classifier",
        "version": "1.0.0",
        "task": "classification",
        "labels": ["VALIDE", "REFUSE", "EN_ATTENTE"],
        "input_type": "text"
    }

@router.post("/predict", response_model=PredictResponse)
def predict(request: Request, body: PredictRequest):
    if not request.app.state.model:
        raise HTTPException(status_code=503, detail="Modèle non chargé")
    
    if not body.text or len(body.text.strip()) == 0:
        raise HTTPException(status_code=422, detail="Texte vide")
        
    res = predict_single(request.app.state.model, body.text)
    return res

@router.post("/predict/batch", response_model=BatchResponse)
def predict_batch(request: Request, body: BatchRequest):
    if len(body.texts) > body.max_items:
        raise HTTPException(status_code=400, detail=f"Dépasse max_items ({body.max_items})")
    
    start_time = time.time()
    results = []
    for t in body.texts:
        p = predict_single(request.app.state.model, t)
        results.append({"text": t, "prediction": p["prediction"], "confidence": p["confidence"]})
    
    return {
        "predictions": results,
        "total": len(results),
        "processing_time_ms": round((time.time() - start_time) * 1000, 2)
    }