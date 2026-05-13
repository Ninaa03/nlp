from database.db import SessionLocal

from database.models import UserAnswer

def history_service():

    db = SessionLocal()

    answers = db.query(UserAnswer).all()

    result = []

    for item in answers:

        result.append({

            "id": item.id,

            "category": item.category,

            "difficulty": item.difficulty,

            "weakness": item.weakness,

            "question": item.question,

            "user_answer": item.user_answer,

            "analysis": item.analysis,

            "is_correct": item.is_correct
        })

    db.close()

    return result