from database.db import SessionLocal

from database.models import UserAnswer

from utils.helper import (
    calculate_accuracy,
    adaptive_difficulty
)

def analytics_service():

    db = SessionLocal()

    answers = db.query(UserAnswer).all()

    total = len(answers)

    correct = len([
        x for x in answers if x.is_correct
    ])

    wrong = total - correct

    accuracy = calculate_accuracy(
        correct,
        total
    )

    suggested_difficulty = adaptive_difficulty(
        accuracy
    )

    db.close()

    return {

        "total_questions": total,

        "correct_answers": correct,

        "wrong_answers": wrong,

        "accuracy": accuracy,

        "suggested_difficulty":
        suggested_difficulty
    }

def weakness_analysis_service():

    db = SessionLocal()

    answers = db.query(UserAnswer).all()

    weakness_count = {}

    for item in answers:

        weakness = item.weakness

        if weakness not in weakness_count:

            weakness_count[weakness] = 0

        weakness_count[weakness] += 1

    db.close()

    return weakness_count