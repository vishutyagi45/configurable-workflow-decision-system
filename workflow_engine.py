import json
from rule_engine import evaluate_rule

# Load workflow configuration
with open("config/workflow_config.json") as f:
    WORKFLOWS = json.load(f)


def execute_workflow(workflow_name, data):

    workflow = WORKFLOWS.get(workflow_name)

    if not workflow:
        return {
            "error": "Workflow not found"
        }

    rules = workflow["rules"]

    audit = []

    for rule in rules:

        result = evaluate_rule(data, rule)

        # Detailed audit explanation
        audit.append({
            "rule": rule["name"],
            "field": rule["field"],
            "expected_condition": f"{rule['field']} {rule['operator']} {rule['value']}",
            "actual_value": data.get(rule["field"]),
            "result": "PASS" if result else "FAIL"
        })

        if not result:
            return {
                "decision": workflow["failure_state"],
                "audit": audit
            }

    return {
        "decision": workflow["success_state"],
        "audit": audit
    }