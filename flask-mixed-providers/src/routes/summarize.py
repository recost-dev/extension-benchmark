"""POST /summarize — proxies to Anthropic."""
from flask import Blueprint, jsonify, request

from providers.anthropic_helper import summarize, summarize_with_style
from common.schemas import SummarizeRequest, SummarizeResponse

bp = Blueprint("summarize", __name__)


@bp.post("/summarize")
def summarize_route():
    payload = SummarizeRequest.model_validate(request.get_json(force=True))
    if payload.style:
        result = summarize_with_style(payload.text, payload.style)
    else:
        result = summarize(payload.text)
    return jsonify(SummarizeResponse(summary=result).model_dump())
