
import uuid
import json
from enum import Enum
from typing import List, Dict, Optional, Any

class ContractStatus(Enum):
    PENDING = "PENDING"
    NEGOTIATING = "NEGOTIATING"
    SIGNED = "SIGNED"
    EXPIRED = "EXPIRED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

class MicroContract:
    def __init__(self, requester_id: str, provider_id: str, task_desc: str, price: float, latency_ms: int, version: int = 1):
        self.contract_id = str(uuid.uuid4())
        self.requester_id = requester_id
        self.provider_id = provider_id
        self.task_description = task_desc
        self.price = price
        self.latency_ms = latency_ms
        self.version = version
        self.status = ContractStatus.PENDING

    def update(self, new_price: float = None, new_latency: int = None, version: int = None):
        if new_price is not None: self.price = new_price
        if new_latency is not None: self.latency_ms = new_latency
        if version is not None: self.version = version
        self.status = ContractStatus.NEGOTIATING

    def sign(self):
        self.status = ContractStatus.SIGNED

    def to_dict(self) -> Dict:
        return {
            "contract_id": self.contract_id,
            "requester_id": self.requester_id,
            "provider_id": self.provider_id,
            "task_description": self.task_description,
            "price": self.price,
            "latency_ms": self.latency_ms,
            "version": self.version,
            "status": self.status.value
        }

class NegotiationEngine:
    def __init__(self):
        self.active_sessions: Dict[str, MicroContract] = {}

    def propose(self, requester_id: str, provider_id: str, task: str, price: float, latency: int) -> MicroContract:
        contract = MicroContract(requester_id, provider_id, task, price, latency)
        self.active_sessions[contract.contract_id] = contract
        print(f"[Negotiation] New Proposal: {contract.contract_id} | Price: {price}")
        return contract

    def counter_offer(self, contract_id: str, new_price: float, new_latency: int) -> Optional[MicroContract]:
        if contract_id not in self.active_sessions:
            return None
        contract = self.active_sessions[contract_id]
        contract.update(new_price=new_price, new_latency=new_latency, version=contract.version + 1)
        print(f"[Negotiation] Counter-Offer: {contract.contract_id} | New Price: {new_price}")
        return contract

    def accept(self, contract_id: str) -> bool:
        if contract_id in self.active_sessions:
            self.active_sessions[contract_id].sign()
            print(f"[Negotiation] Contract SIGNED: {contract_id}")
            return True
        return False

    def reject(self, contract_id: str):
        if contract_id in self.active_sessions:
            self.active_sessions[contract_id].status = ContractStatus.FAILED
            print(f"[Negotiation] Contract REJECTED: {contract_id}")
            return True
        return False
