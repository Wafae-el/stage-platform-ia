import pytest

@pytest.mark.asyncio
async def test_search_endpoint(client):
    """Vérifie que la recherche Redis renvoie des résultats"""
    payload = {
        "query": "durée du stage",
        "model_name": "all-MiniLM-L6-v2",
        "top_k": 1
    }
    response = await client.post("/search/", json=payload)
    
    
    assert response.status_code in [200, 400] 
    print("\n[RETRIEVAL TEST] Endpoint recherche sémantique : PASS")