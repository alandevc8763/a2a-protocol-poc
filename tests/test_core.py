import pytest
import sys
import os
import json

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from handshake_engine import A2AHandshakeEngine, SemanticEmbeddingMatcher, Capability
from negotiation_engine import NegotiationEngine, ContractStatus
from settlement_engine import SettlementEngine, ProofOfExecution, SettlementStatus

@pytest.fixture
def mock_registry():
    return [
        {"agent_id": "agent_test_1", "capability_id": "cap_test_1", "description": "test capability", "score": 1.0}
    ]

def test_handshake_engine():
    matcher = SemanticEmbeddingMatcher()
    engine = A2AHandshakeEngine(matcher)
    
    # Create a mock capability
    cap = Capability("cap_1", "pdf extraction", "ai", 1.0, 100)
    caps = [cap]
    
    # Test successful match
    match = engine.match_capability("I need pdf extraction", caps)
    assert match is not None
    assert match.skill_id == "cap_1"
    
    # Test failed match
    match_fail = engine.match_capability("I want to buy a car", caps)
    assert match_fail is None

def test_negotiation_engine():
    engine = NegotiationEngine()
    requester = "client_a"
    provider = "provider_b"
    task = "test task"
    price = 5.0
    latency = 100

    # Test Propose
    contract = engine.propose(requester, provider, task, price, latency)
    assert contract.requester_id == requester
    assert contract.provider_id == provider
    assert contract.price == price
    assert contract.status == ContractStatus.PENDING

    # Test Accept
    success = engine.accept(contract.contract_id)
    assert success is True
    assert engine.active_sessions[contract.contract_id].status == ContractStatus.SIGNED

    # Test Reject
    contract2 = engine.propose(requester, provider, "fail task", 1.0, 10)
    engine.reject(contract2.contract_id)
    assert engine.active_sessions[contract2.contract_id].status == ContractStatus.FAILED

def test_settlement_engine():
    engine = SettlementEngine()
    contract_id = "test_contract"
    terms = {
        "required_result_fields": ["data"],
        "payment_amount": 1.0
    }
    
    engine.register_contract_for_settlement(contract_id, terms)
    assert engine.get_contract_status(contract_id)["status"] == SettlementStatus.PENDING.value

    # Test Successful Settlement
    result_data = {"data": "success_payload"}
    proof = ProofOfExecution(contract_id, result_data, "sig_test")
    
    outcome = engine.process_proof(contract_id, proof)
    assert outcome["success"] is True
    assert engine.get_contract_status(contract_id)["status"] == SettlementStatus.SETTLED.value

    # Test Failed Settlement (Missing field)
    contract_id_fail = "fail_contract"
    engine.register_contract_for_settlement(contract_id_fail, terms)
    bad_proof = ProofOfExecution(contract_id_fail, {"wrong_field": "oops"}, "sig_bad")
    outcome_fail = engine.process_proof(contract_id_fail, bad_proof)
    assert outcome_fail["success"] is False
    assert engine.get_contract_status(contract_id_fail)["status"] == SettlementStatus.FAILED.value
