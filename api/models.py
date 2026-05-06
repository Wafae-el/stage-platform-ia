from pydantic import BaseModel, Field
from typing import List

class PredictRequest(BaseModel):
    
    text: str = Field(
        ..., 
        description="Le sujet du stage que l'étudiant a saisi",
        json_schema_extra={"example": "Développement d'une application de gestion de stock avec React et Node.js"}
    )

class PredictResponse(BaseModel):
    prediction: str = Field(..., description="Le label prédit (VALIDE, REFUSE, EN_ATTENTE)")
    confidence: float = Field(..., description="Le score de confiance entre 0 et 1")
    processing_time_ms: float = Field(..., description="Temps de réponse de l'IA en millisecondes")

class BatchRequest(BaseModel):
    texts: List[str] = Field(
        ..., 
        description="Liste des sujets de stage à traiter en lot",
        json_schema_extra={"example": ["Stage Informatique", "Projet IA", "Rien"]}
    )
    max_items: int = Field(50, description="Nombre maximum de textes par requête")

class BatchResponse(BaseModel):
    predictions: List[dict] = Field(..., description="Liste des résultats individuels")
    total: int = Field(..., description="Nombre total de dossiers traités")
    processing_time_ms: float = Field(..., description="Temps total de traitement")