# backend/tests/test_meta_endpoints.py
import pytest

# --- /api/presets -------------------------------------------------------------

@pytest.mark.anyio
async def test_presets_ok(client):
    r = await client.get("/api/presets")
    assert r.status_code == 200
    data = r.json()

    # Clés minimales attendues depuis presets.yaml
    for key in ("types", "sectors", "tones", "channels", "deliverables"):
        assert key in data, f"Clé manquante dans /api/presets: {key}"

    # Sanity checks
    assert isinstance(data["types"], list) and len(data["types"]) >= 1
    assert any(t.get("type") in ("creatif", "marketing", "produit") for t in data["types"])

# --- /api/templates/{brief_type} ---------------------------------------------

@pytest.mark.anyio
@pytest.mark.parametrize("brief_type", ["creatif", "marketing", "produit"])
async def test_templates_known_types(client, brief_type):
    r = await client.get(f"/api/templates/{brief_type}")
    assert r.status_code == 200
    payload = r.json()
    assert payload["type"] == brief_type
    assert isinstance(payload["sections"], list)
    # On s'assure qu'il y a au moins 3 sections déclarées
    assert len(payload["sections"]) >= 3

@pytest.mark.anyio
async def test_templates_unknown_type(client):
    r = await client.get("/api/templates/inconnu")
    # Selon l'implémentation proposée, on renvoie 404 si type inconnu
    assert r.status_code == 404
