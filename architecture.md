Configurable Workflow Decision System Architecture

1. Introduction

In this project I designed a configurable workflow decision system that processes incoming requests and evaluates rules before producing a final decision. 
The goal of the system is to support multiple business workflows without changing the application code.

Instead of hardcoding rules inside the program, the workflows are defined using configuration files. 
This makes the system flexible and easier to maintain when business requirements change.

2. Example Workflow

For example, a loan approval workflow can evaluate rules such as:

- age >= 21
- salary >= 30000

If all rules pass, the system returns APPROVED. If any rule fails, the request is rejected.

3. System Architecture

Client → API Layer → Workflow Engine → Rule Engine → Decision → Audit Log

This architecture separates responsibilities between components. 
The API handles requests, the workflow engine manages the execution flow, and the rule engine evaluates the business rules.

4. Components

API Layer  
The API layer is implemented using FastAPI and exposes REST endpoints that allow clients to submit workflow requests.

Workflow Engine  
The workflow engine controls the execution process. It loads the workflow configuration, evaluates rules, and produces the final decision.

Rule Engine  
The rule engine evaluates each rule defined in the configuration file. Each rule checks a condition against the input data.

Configuration Module  
Workflow rules are stored in a JSON configuration file. This allows workflows to be updated without modifying the source code.

Audit Logging  
Each decision includes an audit record that shows which rules were evaluated and their results. This helps explain how the final decision was made.

Idempotency Handling  
To prevent duplicate processing, the system tracks previously processed request IDs. If the same request is received again, the previous result is returned.

5. Data Flow

1. Client sends a request to the API
2. API validates the request format
3. Workflow engine loads the workflow configuration
4. Rule engine evaluates rules
5. A decision is generated
6. Audit information is recorded
7. Response is returned to the client

6. Failure Handling

The system handles errors such as missing fields, invalid input values, and rule evaluation failures. Duplicate requests are handled using idempotency logic.

7. Scalability Considerations

In larger systems the API layer can be scaled horizontally using multiple server instances behind a load balancer. Workflow execution can also be handled asynchronously using message queues.

8. Tradeoffs

For simplicity the current implementation stores workflow rules in JSON files. In large scale systems these configurations could be stored in a database or configuration service.
