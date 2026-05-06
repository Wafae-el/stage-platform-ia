import os
import numpy as np
from sentence_transformers import SentenceTransformer
from redis import Redis
from redis.commands.search.field import VectorField, TextField
from redis.commands.search.index_definition import IndexDefinition, IndexType
from constraints import MODELS_CONFIG, REDIS_HOST, REDIS_PORT, REDIS_PASSWORD

loaded_models = {}


def get_model(model_name: str):
    if model_name not in loaded_models:
        loaded_models[model_name] = SentenceTransformer(
            MODELS_CONFIG[model_name]["name"], 
            cache_folder="./models" 
        )
    return loaded_models[model_name]

def get_redis_conn():
    return Redis(
        host=REDIS_HOST, 
        port=REDIS_PORT, 
        password=REDIS_PASSWORD, 
        decode_responses=True
    )

def create_index(model_name: str):
    client = get_redis_conn()
    dim = MODELS_CONFIG[model_name]["dimension"]
    index_name = f"idx:{model_name}"
    
    try:
        client.ft(index_name).info()
        print(f" Index {index_name} déjà prêt.")
    except:
        
        schema = (
            TextField("text"),
            VectorField("vector", "HNSW", {
                "TYPE": "FLOAT32", 
                "DIM": dim, 
                "DISTANCE_METRIC": "COSINE"
            })
        )
        client.ft(index_name).create_index(
            fields=schema, 
            definition=IndexDefinition(prefix=[f"doc:{model_name}:"], index_type=IndexType.HASH)
        )
        print(f" Index {index_name} créé automatiquement sur le Cloud.")