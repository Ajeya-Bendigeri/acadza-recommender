from utils.normalizer import normalize_marks

def analyze_sessions(sessions):
    total_marks = 0
    total_attempts = 0
    total_time = 0
    total_questions = 0

    subject_stats = {}

    for s in sessions:
        marks = normalize_marks(s.marks or 0)
        

        total_marks += marks 
        total_attempts += s.attempted or 0
        total_time += s.time_taken_minutes or 0
        total_questions += s.total_questions or 0

        subject = s.subject

        if subject not in subject_stats:
            subject_stats[subject] = {"marks": 0, "attempts": 0}

        subject_stats[subject]["marks"] += marks
        subject_stats[subject]["attempts"] += s.attempted or 0

    avg_score = total_marks / len(sessions) if sessions else 0
    avg_speed = total_time / total_attempts if total_attempts else 0
    accuracy = total_attempts / total_questions if total_questions else 0

    weak_subjects = sorted(
        subject_stats.items(),
        key=lambda x: x[1]["marks"]
    )[:2]

    weak_subjects = [subject for subject, _ in weak_subjects]

    return {
        "avg_score": avg_score,
        "avg_time_per_question": avg_speed,
        "accuracy": accuracy,
        "subject_breakdown": subject_stats,
        "weak_subjects": weak_subjects
    }