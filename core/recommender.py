from core.analyzer import analyze_sessions
from core.question_selector import select_questions_full
import json
import os

CONFIG_PATH = os.path.join("config", "dost_config.json")
with open(CONFIG_PATH) as f:
    DOST_CONFIG = json.load(f)


def generate_plan(analysis, sessions):
    steps = []

    weak_subjects = analysis.get("weak_subjects", [])

    chapter_count = {}
    for s in sessions:
        subject = getattr(s, "subject", None)
        chapters = getattr(s, "chapters", []) or []

        if subject in weak_subjects:
            for ch in chapters:
                chapter_count[ch] = chapter_count.get(ch, 0) + 1

    weak_chapters = sorted(chapter_count, key=chapter_count.get, reverse=True)[:2]

    step_num = 1

    for subject in weak_subjects:
        dost_params = DOST_CONFIG.get("practiceAssignment", {}).get("params", {})

        difficulty_map = {"easy": 1, "medium": 2, "hard": 3}
        difficulty_val = dost_params.get("difficulty", {}).get("default", "easy") \
            if isinstance(dost_params.get("difficulty"), dict) else dost_params.get("difficulty", "easy")
        difficulty = difficulty_map.get(difficulty_val, 2)

        type_split_config = dost_params.get("type_split", {})
        type_split = type_split_config.get("default", {}) if isinstance(type_split_config, dict) else {}
        limit = 0
        for v in type_split.values():
            try:
                limit += int(v)
            except (ValueError, TypeError):
                limit += 1

        questions = select_questions_full(
            subject=subject,
            chapters=weak_chapters,
            difficulty=difficulty,
            limit=limit
        )

        steps.append({
            "step": step_num,
            "dost": "practiceAssignment",
            "subject": subject,
            "chapters": weak_chapters,
            "questions": questions,
            "reason": f"Weak in {subject}",
            "message": "Focus on these chapters to improve your understanding",
            "parameters": dost_params
        })

        step_num += 1

    return steps