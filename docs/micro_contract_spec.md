# A2A-Protocol: Micro-Contract Negotiation Specification (v0.1-alpha)

## 1. Overview
The Micro-Contract layer enables autonomous agents to negotiate terms of service, ensuring that task execution is governed by verifiable, machine-readable agreements.

## 2. The Micro-Contract Structure
A contract is a signed JSON object containing:

### A. Identity & Task
- `contract_id`: Unique UUID.
- `requester_id`: Identity of the agent requesting the service.
- `provider_id`: Identity of the agent providing the service.
- `task_description`: Semantic description of the work to be performed.

### B. Terms of Service (The "Price & SLA")
- `price_terms`:
    - `amount`: Numerical value.
    - `currency`: e.g., "tokens", "credits", "USD_stable".
- `performance_sla`:
    - `max_latency_ms`: Maximum acceptable response time.
    - `retry_policy`: Number of allowed retries before failure.
- `quality_criteria`:
    - `min_confidence_score`: Minimum required LLM confidence.
    - `schema_compliance`: Boolean (must adhere to a specific JSON schema).

### C. Status & Lifecycle
- `status`: `PENDING` | `NEGOTIATING` | `SIGNED` | `EXPIRED` | `COMPLETED` | `FAILED`
- `version`: Incremental version for counter-offers.

## 3. Negotiation Lifecycle (State Machine)

1.  **Proposal (Requester $ightarrow$ Provider)**: Requester sends an initial `ContractProposal`.
2.  **Counter-Offer (Provider $ightarrow$ Requester)**: Provider responds with a modified version (e.g., higher price, lower SLA).
3.  **Acceptance/Rejection**: 
    - `ACCEPT`: Both parties sign the current version.
    - `REJECT`: Negotiation terminates.
4.  **Execution**: Upon `SIGNED` status, the task is triggered.
5.  **Settlement**: Upon `COMPLETED`, the payment/credits are transferred.

## 4. Security & Trust
- **Cryptographic Signatures**: Every state change must be signed by the respective agent's private key.
- **Verifiable Proofs**: Providers must submit a "Proof of Execution" (e.g., a hash of the output) to trigger settlement.