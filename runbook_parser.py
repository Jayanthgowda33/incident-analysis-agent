def get_severity_from_rules(error_rate):
    if error_rate > 10:
        return "high"
    return "medium"