def extract_question_id(q):
    _id = q.get("_id")

    if isinstance(_id, dict) and "$oid" in _id:
        return _id["$oid"]

    return str(_id)