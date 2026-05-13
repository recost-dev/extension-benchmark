"""POST /classify — proxies to Cohere via raw HTTP."""
from flask import Blueprint, jsonify, request

from providers.cohere_helper import classify_raw
from common.schemas import ClassifyRequest, ClassifyResponse

bp = Blueprint("classify", __name__)


@bp.post("/classify")
def classify_route():
    payload = ClassifyRequest.model_validate(request.get_json(force=True))
    classifications = classify_raw(payload.inputs)
    return jsonify(ClassifyResponse(classifications=classifications).model_dump())
