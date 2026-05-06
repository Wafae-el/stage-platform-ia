import pytest

@pytest.mark.asyncio
async def test_rag_prediction(client):
    """Vérifie le flux complet : Question -> Prediction IA"""
    payload = {
        "text": "Quelle est la durée minimale d'un stage à l'ESITH ?"
    }
    response = await client.post("/predict", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert "prediction" in data
    assert "confidence" in data
    print(f"\n[CHAT TEST] Input: {payload['text']} | Result: {data['prediction']} : PASS")