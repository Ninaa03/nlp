# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from pydantic import BaseModel

# from database.db import SessionLocal, engine
# from database.models import Base, UserAnswer

# from rag.rag_engine import retrieve_context

# import requests
# import json
# import re

# # ======================================================
# # DATABASE INIT
# # ======================================================

# Base.metadata.create_all(bind=engine)

# # ======================================================
# # FASTAPI INIT
# # ======================================================

# app = FastAPI()

# # ======================================================
# # CORS
# # ======================================================

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # ======================================================
# # OLLAMA CONFIG
# # ======================================================

# OLLAMA_URL = "http://localhost:11434/api/generate"

# MODEL_NAME = "qwen2:1.5b"

# # ======================================================
# # REQUEST MODELS
# # ======================================================

# class QuestionRequest(BaseModel):

#     category: str

#     difficulty: str


# class EvaluationRequest(BaseModel):

#     category: str

#     question: str

#     user_answer: str

# # ======================================================
# # ROOT
# # ======================================================

# @app.get("/")

# def root():

#     return {
#         "message": "SMARTTOEFL AI Backend Running"
#     }

# # ======================================================
# # GENERATE QUESTION
# # ======================================================

# @app.post("/generate-question")

# def generate_question(req: QuestionRequest):

#     # ==================================================
#     # RAG CONTEXT
#     # ==================================================

#     context = retrieve_context(req.category)

#     # ==================================================
#     # USER WEAKNESS
#     # ==================================================

#     db = SessionLocal()

#     latest_answer = db.query(UserAnswer).order_by(
#         UserAnswer.id.desc()
#     ).first()

#     weakness_focus = ""

#     if latest_answer:

#         weakness_focus = latest_answer.weakness

#     db.close()

#     # ==================================================
#     # PROMPT
#     # ==================================================

#     prompt = f"""
# You are an official TOEFL question maker.

# Use this TOEFL grammar knowledge:

# {context}

# Focus on this user weakness:

# {weakness_focus}

# Generate EXACTLY ONE TOEFL Structure multiple choice question.

# IMPORTANT RULES:
# - DO NOT ask essay questions
# - DO NOT ask open-ended questions
# - MUST be multiple choice
# - MUST contain a blank (____)
# - MUST contain 4 answer options
# - ONLY one correct answer
# - Academic English style
# - TOEFL grammar style
# - Keep question short

# GOOD EXAMPLE:

# Question:
# The professor, together with his students, ____ attending the seminar.

# Options:
# A. are
# B. were
# C. is
# D. have

# Correct Answer:
# C

# Explanation:
# The subject is singular ("professor"), so use singular verb "is".

# NOW GENERATE A NEW QUESTION.

# Return ONLY valid JSON.

# Format:

# {{
#   "question": "",
#   "options": [
#     "",
#     "",
#     "",
#     ""
#   ],
#   "correct_answer": "",
#   "explanation": ""
# }}
# """

#     # ==================================================
#     # REQUEST TO OLLAMA
#     # ==================================================

#     response = requests.post(
#         OLLAMA_URL,
#         json={
#             "model": MODEL_NAME,
#             "prompt": prompt,
#             "stream": False
#         }
#     )

#     # ==================================================
#     # SAFE JSON
#     # ==================================================

#     try:

#         result = response.json()

#     except Exception as e:

#         return {
#             "error": "Failed to parse Ollama response",
#             "details": str(e)
#         }

#     print("OLLAMA RESPONSE:")
#     print(result)

#     # ==================================================
#     # CHECK RESPONSE
#     # ==================================================

#     if "response" not in result:

#         return {
#             "error": "Ollama response error",
#             "details": result
#         }

#     raw_text = result["response"]

#     # ==================================================
#     # CLEAN JSON
#     # ==================================================

#     clean_text = re.sub(
#         r"```json|```",
#         "",
#         raw_text
#     ).strip()

#     print("CLEANED TEXT:")
#     print(clean_text)

#     # ==================================================
#     # PARSE MODEL JSON
#     # ==================================================

#     try:

#         parsed = json.loads(clean_text)

#         return parsed

#     except Exception as e:

#         return {
#             "error": "Invalid JSON from model",
#             "details": str(e),
#             "raw": raw_text
#         }

# # ======================================================
# # EVALUATE ANSWER
# # ======================================================

# @app.post("/evaluate-answer")

# def evaluate_answer(req: EvaluationRequest):

#     # ==================================================
#     # RAG CONTEXT
#     # ==================================================

#     context = retrieve_context(req.question)

#     # ==================================================
#     # PROMPT
#     # ==================================================

#     prompt = f"""
# You are an expert TOEFL tutor.

# Use this grammar knowledge:

# {context}

# Question:
# {req.question}

# User Answer:
# {req.user_answer}

# Tasks:
# 1. Determine if answer is correct
# 2. Detect user's grammar weakness
# 3. Explain why
# 4. Give grammar explanation
# 5. Give improvement suggestion

# Return ONLY valid JSON.

# Format:

# {{
#   "is_correct": true,
#   "weakness": "",
#   "analysis": "",
#   "grammar_tip": "",
#   "improvement": ""
# }}
# """

#     # ==================================================
#     # REQUEST TO OLLAMA
#     # ==================================================

#     response = requests.post(
#         OLLAMA_URL,
#         json={
#             "model": MODEL_NAME,
#             "prompt": prompt,
#             "stream": False
#         }
#     )

#     # ==================================================
#     # SAFE JSON
#     # ==================================================

#     try:

#         result = response.json()

#     except Exception as e:

#         return {
#             "error": "Failed to parse Ollama response",
#             "details": str(e)
#         }

#     print("OLLAMA RESPONSE:")
#     print(result)

#     # ==================================================
#     # CHECK RESPONSE
#     # ==================================================

#     if "response" not in result:

#         return {
#             "error": "Ollama response error",
#             "details": result
#         }

#     raw_text = result["response"]

#     # ==================================================
#     # CLEAN JSON
#     # ==================================================

#     clean_text = re.sub(
#         r"```json|```",
#         "",
#         raw_text
#     ).strip()

#     print("CLEANED TEXT:")
#     print(clean_text)

#     # ==================================================
#     # PARSE MODEL JSON
#     # ==================================================

#     try:

#         parsed = json.loads(clean_text)

#         # ==============================================
#         # SAVE DATABASE
#         # ==============================================

#         db = SessionLocal()

#         save_answer = UserAnswer(

#             category=req.category,

#             difficulty="Intermediate",

#             weakness=parsed["weakness"],

#             question=req.question,

#             user_answer=req.user_answer,

#             analysis=parsed["analysis"],

#             is_correct=parsed["is_correct"]
#         )

#         db.add(save_answer)

#         db.commit()

#         db.close()

#         return parsed

#     except Exception as e:

#         return {
#             "error": "Invalid JSON from model",
#             "details": str(e),
#             "raw": raw_text
#         }

# # ======================================================
# # HISTORY
# # ======================================================

# @app.get("/history")

# def get_history():

#     db = SessionLocal()

#     answers = db.query(UserAnswer).all()

#     result = []

#     for item in answers:

#         result.append({

#             "id": item.id,

#             "category": item.category,

#             "difficulty": item.difficulty,

#             "weakness": item.weakness,

#             "question": item.question,

#             "user_answer": item.user_answer,

#             "analysis": item.analysis,

#             "is_correct": item.is_correct
#         })

#     db.close()

#     return result

# # ======================================================
# # ANALYTICS
# # ======================================================

# @app.get("/analytics")

# def analytics():

#     db = SessionLocal()

#     answers = db.query(UserAnswer).all()

#     total = len(answers)

#     correct = len([
#         x for x in answers if x.is_correct
#     ])

#     wrong = total - correct

#     accuracy = 0

#     if total > 0:

#         accuracy = round(
#             (correct / total) * 100,
#             2
#         )

#     db.close()

#     return {

#         "total_questions": total,

#         "correct_answers": correct,

#         "wrong_answers": wrong,

#         "accuracy": accuracy
#     }

# # ======================================================
# # WEAKNESS ANALYSIS
# # ======================================================

# @app.get("/weakness-analysis")

# def weakness_analysis():

#     db = SessionLocal()

#     answers = db.query(UserAnswer).all()

#     weakness_count = {}

#     for item in answers:

#         weakness = item.weakness

#         if weakness not in weakness_count:

#             weakness_count[weakness] = 0

#         weakness_count[weakness] += 1

#     db.close()

#     return weakness_count



from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from database.db import engine
from database.models import Base

from api.question_api import router as question_router
from api.evaluation_api import router as evaluation_router
from api.analytics_api import router as analytics_router

from api.history_api import (
    router as history_router
)

from api.recommendation_api import (
    router as recommendation_router
)



# ==========================================
# DATABASE INIT
# ==========================================

Base.metadata.create_all(bind=engine)

# ==========================================
# FASTAPI
# ==========================================

app = FastAPI()

# ==========================================
# CORS
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(history_router)

app.include_router(recommendation_router)

# ==========================================
# ROOT
# ==========================================

@app.get("/")

def root():

    return {
        "message": "SMARTTOEFL AI Backend Running"
    }

# ==========================================
# ROUTERS
# ==========================================

app.include_router(question_router)

app.include_router(evaluation_router)

app.include_router(analytics_router)