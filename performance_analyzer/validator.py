def validate_score(score):
    try:
        val = float(score)
        if 0.0 <= val <= 100.0:
            return True, val
        return False, 0.0
    except (ValueError, TypeError):
        return False, 0.0