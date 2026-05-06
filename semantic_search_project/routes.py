from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
import numpy as np
from redis.commands.search.query import Query
from functions import get_model, get_redis_conn, MODELS_CONFIG

router = APIRouter()

class EncodeRequest(BaseModel):
    texts: List[str]
    model_name: str

class SearchRequest(BaseModel):
    query: str
    model_name: str
    top_k: int = 5

@router.get("/models/")
async def list_models():
    return MODELS_CONFIG

@router.post("/encode/")
async def encode_texts(req: EncodeRequest):
    if req.model_name not in MODELS_CONFIG:
        raise HTTPException(status_code=400, detail="Modèle non supporté")
    
    model = get_model(req.model_name)
    r = get_redis_conn()
    
    for text in req.texts:
        vector = model.encode(text).astype(np.float32).tobytes()
        doc_id = f"doc:{req.model_name}:{hash(text)}"
        r.hset(doc_id, mapping={"text": text, "vector": vector})
    
    return {"message": f"{len(req.texts)} textes encodés et stockés."}

@router.post("/search/")
async def search_similar(req: SearchRequest):
    if req.model_name not in MODELS_CONFIG:
        raise HTTPException(status_code=400, detail="Modèle inconnu")
    
    model = get_model(req.model_name)
    r = get_redis_conn()
    query_vector = model.encode(req.query).astype(np.float32).tobytes()
    
    index_name = f"idx:{req.model_name}"
    
    q = Query(f"*=>[KNN {req.top_k} @vector $vec AS score]")\
        .return_fields("text", "score")\
        .sort_by("score")\
        .dialect(2)
    
    res = r.ft(index_name).search(q, query_params={"vec": query_vector})
    return [{"text": doc.text, "similarity": 1 - float(doc.score)} for doc in res.docs]