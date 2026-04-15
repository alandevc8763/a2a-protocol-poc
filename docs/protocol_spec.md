# A2A-Protocol: Semantic Handshake Specification (v0.1-alpha)

## 1. Overview
The A2A-Protocol defines a standardized, semantic-native method for autonomous agents to discover, describe, and negotiate capabilities across heterogeneous frameworks.

## 2. The Capability Descriptor (CD)
Every agent must be able to generate a JSON-LD compatible Capability Descriptor.

### Schema Definition:
- agent_id: Unique identifier (DID-based).
- domain: High-level functional area (e.g., "data_analysis", "web_research").
- skills: List of atomic capability objects.
    - skill_id: Unique identifier for the skill.
    - description: Natural language description (for semantic matching).
    - input_schema: JSON Schema for required inputs.
    - output_schema: JSON Schema for returned outputs.
    - complexity_score: Normalized integer (1-10).
- constraints:
    - max_latency: Maximum acceptable response time (ms).
    - max_cost: Maximum token/credit cost per invocation.
    - security_level: Required clearance.
- metadata: Versioning, provider info, and timestamps.

## 3. The Handshake Flow
1. Discovery: Agent A broadcasts a "Requirement Request".
2. Capability Match: Potential Agent B responds with its Capability Descriptor.
3. Semantic Evaluation: Agent A uses an LLM-based semantic matcher.
4. Constraint Negotiation: Agent A proposes constraints. Agent B accepts/counters.
5. Handshake Success: A signed Session Token is exchanged.

## 4. Execution & Settlement (Phase 3)
This phase ensures that the agentic interaction is closed-loop and verifiable.

### 4.1 Proof of Execution (PoE)
The executing agent must provide a PoE upon task completion.
- **Payload**: Result data + Signature + Timestamp.
- **Proof Hash**: A SHA-256 hash of the payload to ensure integrity.

### 4.2 Settlement Lifecycle
1. **Registration**: The contract is registered with the Settlement Engine.
2. **Verification**: The engine validates the PoE against the Micro-Contract's required result fields.
3. **Settlement**: Upon successful verification, value transfer is triggered (simulated/on-chain), and the contract is marked as `SETTLED`.
