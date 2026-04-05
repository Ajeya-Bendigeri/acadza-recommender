def calculate_score(analysis):
    """
    Calculate overall student score based on:
    - avg_score (performance)
    - accuracy
    - speed (lower time = better)
    """

    avg_score = analysis.get("avg_score", 0)
    accuracy = analysis.get("accuracy", 0)
    avg_time = analysis.get("avg_time_per_question", 0)

    speed_score = max(0, 100 - avg_time)

    score = (
        (avg_score * 0.5) +
        (accuracy * 100 * 0.3) +
        (speed_score * 0.2)
    )

    return round(score, 2)


def get_strength_weakness(subject_breakdown):
    """
    Identify strongest and weakest subjects
    based on total marks
    """

    if not subject_breakdown:
        return "N/A", "N/A"

    sorted_subjects = sorted(
        subject_breakdown.items(),
        key=lambda x: x[1]["marks"]
    )

    weakness = sorted_subjects[0][0]
    strength = sorted_subjects[-1][0]

    return strength, weakness


def get_focus_area(analysis):
    """
    Decide what student should focus on:
    - Speed
    - Accuracy
    - Consistency
    """

    avg_time = analysis.get("avg_time_per_question", 0)
    accuracy = analysis.get("accuracy", 0)

    if avg_time > 120:
        return "Speed"
    elif accuracy < 0.6:
        return "Accuracy"
    else:
        return "Consistency"