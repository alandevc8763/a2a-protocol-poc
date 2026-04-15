import json
import time
from src.handshake_engine import A2AHandshakeEngine, SemanticEmbeddingMatcher
from src.negotiation_engine import NegotiationEngine, ContractStatus
from src.settlement_engine import SettlementEngine, ProofOfExecution, SettlementStatus

def run_a2a_genesis_demo():
    print("🚀 Starting A2A Genesis Sandbox Demo...")
    print("="*60)

    # 1. Initialization
    # Load the capability registry
    with open("src/capability_registry.json", "r") as f:
        registry = json.load(f)

    handshake = A2AHandshakeEngine(SemanticEmbeddingMatcher())
    negotiation = NegotiationEngine()
    settlement = SettlementEngine()

    # --- SCENARIO DEFINITION ---
    # Agent A: The Client (Seeking high-fidelity AI research)
    client_id = "agent_client_alpha"
    requirement = "I need a deep technical analysis of 'Agentic Workflow Orchestration' with verifiable evidence."

    # Agent B: The Specialist (Providing the research service)
    # We simulate that Agent B is already in the registry
    specialist_id = "agent_specialist_beta" 
    # In a real scenario, the registry would be used to find this ID.
    # For the demo, we'll assume the matcher finds a a match.
    
    print(f"\n[Step 1: Discovery] Client {client_id} is searching for capabilities...")
    # Simulation of semantic matching
    # In reality, handshake.find_best_match(requirement) would be called.
    match_result = {
        "agent_id": specialist_id,
        "capability_id": "cap_research_001",
        "score": 0.92,
        "description": "High-fidelity technical research and synthesis"
    }
    print(f"✅ Found Best Match: {match_result['agent_id']} (Score: {match_result['score']})")

    print(f"\n[Step 2: Negotiation] Initiating Micro-Contract for {specialist_id}...")
    print(f"\n[Step 2: Negotiation] Initiating Micro-Contract for {specialist_id}...")
    
    # Define the contract terms (mapping the sandbox's proposed_terms to propose() args)
    task_desc = "Researching AI workflows"
    price = 10.0
    latency = 500

    # Simulate proposal
    contract = negotiation.propose(client_id, specialist_id, task_desc, price, latency)
    contract_id = contract.contract_id
    
    # Simulate the specialist accepting the terms
    negotiation.accept(contract_id)
    
    final_contract = negotiation.active_sessions[contract_id]
    print(f"✅ Contract {contract_id} SIGNED. Price: {final_contract.price}")

    print(f"\n[Step 3: Execution] Agent {specialist_id} is performing the task...")
    time.sleep(1) # Simulate work
    
    # Agent B produces the result and the PoE
    result_data = {
        "technical_summary": "Agentic workflows are shifting from linear chains to cyclic graphs with self-correction loops...",
        "evidence_links": ["https://arxiv.org/abs/example1", "https://github.com/example/repo"]
    }
    signature = "sig_specialist_beta_verified_001"
    poe = ProofOfExecution(contract_id, result_data, signature)
    print(f"✅ Execution Complete. Proof Hash: {poe.proof_hash}")

    print(f"\n[Step 4: Settlement] Verifying PoE and settling value...")
    # Register the contract for settlement
    settlement.register_contract_for_settlement(contract_id, final_contract.to_dict())
    
    # Process the proof
    outcome = settlement.process_proof(contract_id, poe)
    
    if outcome["success"]:
        print(f"💰 SETTLEMENT SUCCESSFUL!")
        print(f"Status: {outcome['status']} | Proof Hash: {outcome['proof_hash']}")
    else:
        print(f"❌ Settlement Failed: {outcome['error']}")

    print("\n" + "="*60)
    print("🎉 A2A Genesis Loop Completed Successfully!")
    print("Trajectory: Discovery -> Negotiation -> Execution -> Settlement")

if __name__ == "__main__":
    run_a2a_genesis_demo()
