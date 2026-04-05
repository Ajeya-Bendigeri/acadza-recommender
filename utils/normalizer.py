import re

def normalize_marks(marks):
    if marks is None:
        return 0

    if isinstance(marks, (int, float)):
        return float(marks)

    marks = str(marks).strip()

    if "/" in marks:
        try:
            obtained = marks.split("/")[0]
            return float(obtained)
        except:
            return 0

    if "+" in marks or "-" in marks:
        try:
            parts = marks.replace("+", "").split()
            total = sum(float(p) for p in parts)
            return total
        except:
            return 0

    try:
        return float(marks)
    except:
        return 0