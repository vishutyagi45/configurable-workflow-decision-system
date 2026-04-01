from fastapi import FastAPI
from workflow_engine import execute_workflow

app = FastAPI()

processed_requests = {}


@app.post("/execute")

def execute(request: dict):

    request_id = request["request_id"]

    if request_id in processed_requests:

        return {
            "message": "Duplicate request",
            "result": processed_requests[request_id]
        }

    workflow = request["workflow"]

    data = request["data"]

    result = execute_workflow(workflow, data)

    processed_requests[request_id] = result

    return result