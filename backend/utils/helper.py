def calculate_accuracy(correct, total):

    if total == 0:

        return 0

    return round(
        (correct / total) * 100,
        2
    )

# ==========================================
# DIFFICULTY ADAPTER
# ==========================================

def adaptive_difficulty(accuracy):

    if accuracy < 40:

        return "Easy"

    elif accuracy < 75:

        return "Intermediate"

    else:

        return "Advanced"