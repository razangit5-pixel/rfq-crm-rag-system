from fastapi.testclient import TestClient
from quote_service.main import app

client = TestClient(app)

def test_quote_basic():
    payload = {
        "client": {"name": "Gulf Eng.", "contact": "omar@client.com", "lang": "en"},
        "currency": "SAR",
        "items": [
            {"sku": "ALR-SL-90W", "qty": 120, "unit_cost": 240.0, "margin_pct": 22},
            {"sku": "ALR-OBL-12V", "qty": 40, "unit_cost": 95.5, "margin_pct": 18}
        ],
        "delivery_terms": "DAP Dammam, 4 weeks",
        "notes": "Spec compliance with Tarsheed."
    }
    r = client.post("/quote", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["client"]["name"] == "Gulf Eng."
    assert len(data["lines"]) == 2
    assert "grand_total" in data
