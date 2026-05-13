from services.ollama_service import ask_ollama

from prompts.evaluation_prompt import (
    generate_evaluation_prompt
)

from utils.json_cleaner import (
    clean_json_response,
    parse_json
)

from rag.rag_engine import retrieve_context

from database.db import SessionLocal

from database.models import UserAnswer

def evaluate_answer_service(req):

    # ==========================================
    # RAG CONTEXT
    # ==========================================

    context = retrieve_context(req.question)

    # ==========================================
    # PROMPT
    # ==========================================

    prompt = generate_evaluation_prompt(
        context,
        req.question,
        req.user_answer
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

    # ==========================================
    # SAVE DATABASE
    # ==========================================

    if "error" not in parsed:

        db = SessionLocal()

        save_answer = UserAnswer(

            category=req.category,

            difficulty="Intermediate",

            weakness=parsed["weakness"],

            question=req.question,

            user_answer=req.user_answer,

            analysis=parsed["analysis"],

            is_correct=parsed["is_correct"]
        )

        db.add(save_answer)

        db.commit()

        db.close()

    return parsed