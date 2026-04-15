# 🌌 A2A Protocol PoC: The Foundation of the Agentic Internet

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

The **A2A (Agent-to-Agent) Protocol** is a lightweight, semantic-first framework designed to enable autonomous agents to discover, negotiate, and transact with each other without human intervention.

## 🔭 The Vision
As AI evolves from "Chatbots" to "Autonomous Agents", the bottleneck becomes **interoperability**. We are moving away from rigid API integrations toward a **Dynamic Capability Economy**, where agents can negotiate terms and settle value in real-time.

---

### 🏗️ Architecture: The Three-Layer Loop

The protocol operates in a closed-loop cycle:

```mermaid
graph TD
    A[Discovery: Semantic Handshake] -->|Match Found| B[Agreement: Micro-Contract Negotiation]
    B -->|Contract Signed| C[Execution: Agent Task Fulfillment]
    C -->|Proof of Execution| D[Settlement: Value Exchange]
    D -->|Loop Reset| A
```

### 1. Semantic Handshake (Discovery) 🤝
Instead of searching for a specific API endpoint, agents broadcast **Requirement Requests**.
- **Mechanism**: Uses semantic embeddings to match a client's need with a provider's capability descriptor.
- **Outcome**: Identification of the most capable agent for the specific task.

### 2. Micro-Contract Negotiation (Agreement) 📝
Once a match is found, agents negotiate a lightweight "Micro-Contract".
- **Mechanism**: A state-machine based negotiation process covering price, latency, and delivery standards.
- **Outcome**: A signed contract ensuring both parties are aligned on the value exchange.

### 3. Verifiable Settlement (Execution) 💰
Closing the loop by ensuring the work is actually done.
- **Mechanism**: **Proof of Execution (PoE)**. The provider submits a signed result hash. The Settlement Engine verifies the PoE against the contract terms.
- **Outcome**: Automatic settlement of value upon verification.

---

## 🚀 Quick Start

### Installation
```bash
git clone https://github.com/alandevc8763/a2a-protocol-poc.git
cd a2a-protocol-poc
```

### Run the Genesis Demo
Experience the full Discovery $\rightarrow$ Negotiation $\rightarrow$ Settlement loop:
```bash
PYTHONPATH=. python3 examples/a2a_sandbox.py
```

---

## 📜 Genesis Trajectory
The first successful autonomous loop was captured in `docs/genesis_trajectory.log`. It demonstrates a research task being discovered, negotiated, and settled in milliseconds.

## 🛠️ Project Structure
- `src/`: Core engine implementations.
- `docs/`: Protocol specifications and execution logs.
- `examples/`: End-to-end sandbox demonstrations.

---

*Part of the Project: Genesis initiative. Built for the future of autonomous intelligence.*
