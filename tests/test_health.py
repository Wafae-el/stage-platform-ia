import pytest

@pytest.mark.asyncio
async def test_api_health(client):
    """Vérifie l'endpoint / (Health Check)"""
    response = await client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    print("\n[HEALTH TEST] API en ligne : PASS")