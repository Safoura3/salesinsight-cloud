"""Tests de l'API REST."""


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_kpis_endpoint(client):
    r = client.get("/api/kpis")
    assert r.status_code == 200
    data = r.get_json()
    assert "chiffre_affaires" in data and "panier_moyen" in data


def test_top_products_endpoint(client):
    r = client.get("/api/top-products?limite=3")
    assert r.status_code == 200
    assert isinstance(r.get_json(), list)


def test_revenue_by_category_endpoint(client):
    r = client.get("/api/revenue-by-category")
    assert r.status_code == 200
    assert "Informatique" in r.get_json()
