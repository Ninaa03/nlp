from services.ollama_service import ask_ollama

from prompts.grammar_prompt import generate_grammar_prompt

from utils.json_cleaner import (
    clean_json_response,
    parse_json
)

from rag.rag_engine import retrieve_context

from database.db import SessionLocal
from database.models import UserAnswer

def generate_question_service(req):

    # ==========================================
    # RAG CONTEXT
    # ==========================================

    context = retrieve_context(req.category)

    # ==========================================
    # USER WEAKNESS
    # ==========================================

    db = SessionLocal()

    latest_answer = db.query(UserAnswer).order_by(
        UserAnswer.id.desc()
    ).first()

    weakness_focus = ""

    if latest_answer:

        weakness_focus = latest_answer.weakness

    db.close()

    # ==========================================
    # PROMPT
    # ==========================================

    prompt = generate_grammar_prompt(
        context,
        weakness_focus,
        req.difficulty,
        req.category
    )

    # ==========================================
    # OLLAMA
    # ==========================================

    result = ask_ollama(prompt)

    if "response" not in result:

        return {
            "error": "Ollama error",
            "details": result
        }

    raw_text = result["response"]

    clean_text = clean_json_response(
        raw_text
    )

    parsed = parse_json(clean_text)

    return parsed   