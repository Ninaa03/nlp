from database.db import SessionLocal

from database.models import UserAnswer

def recommendation_service():

    db = SessionLocal()

    answers = db.query(UserAnswer).all()

    weakness_count = {}

    for item in answers:

        weakness = item.weakness

        if weakness not in weakness_count:

            weakness_count[weakness] = 0

        weakness_count[weakness] += 1

    db.close()

    # ==========================================
    # NO DATA
    # ==========================================

    if not weakness_count:

        return {

            "main_weakness":
            "No Data",

            "recommendation":
            "Start practicing TOEFL Grammar."
        }

    # ==========================================
    # BIGGEST WEAKNESS
    # ==========================================

    biggest_weakness = max(
        weakness_count,
        key=weakness_count.get
    )

    return {

        "main_weakness":
        biggest_weakness,

        "recommendation":
        f"You should focus more on {biggest_weakness} exercises."
    }