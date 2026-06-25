"""
API REST de SalesInsight.

Expose les indicateurs calcules par le module analytics, plus un endpoint
/health utilise par les plateformes cloud pour verifier que le service tourne.
"""
from flask import Blueprint, jsonify, request

from . import analytics

api = Blueprint("api", __name__)


@api.get("/health")
def health():
    """Verification de sante (utilisee par le cloud / les load balancers)."""
    return jsonify({"status": "ok"})


@api.get("/api/kpis")
def get_kpis():
    return jsonify(analytics.kpis())


@api.get("/api/revenue-by-month")
def get_revenue_by_month():
    return jsonify(analytics.revenue_by_month())


@api.get("/api/revenue-by-category")
def get_revenue_by_category():
    return jsonify(analytics.revenue_by_category())


@api.get("/api/revenue-by-region")
def get_revenue_by_region():
    return jsonify(analytics.revenue_by_region())


@api.get("/api/top-products")
def get_top_products():
    limite = request.args.get("limite", default=5, type=int)
    return jsonify(analytics.top_products(limite))
