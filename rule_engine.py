def evaluate_rule(data, rule):

    field = rule["field"]
    operator = rule["operator"]
    value = rule["value"]

    if field not in data:
        return False

    if operator == ">=":
        return data[field] >= value

    if operator == "<=":
        return data[field] <= value

    if operator == ">":
        return data[field] > value

    if operator == "<":
        return data[field] < value

    return False