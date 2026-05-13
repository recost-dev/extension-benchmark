"""POST /chat — proxies to OpenAI."""
from flask import Blueprint, jsonify, request

from providers.openai_helper import complete
from common.schemas import ChatRequest, ChatResponse

bp = Blueprint("chat", __name__)


@bp.post("/chat")
def chat():
    payload = ChatRequest.model_validate(request.get_json(force=True))
    reply = complete(payload.prompt)
    return jsonify(ChatResponse(reply=reply).model_dump())
