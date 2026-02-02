from typing import Dict
from models import PaymentResult


class IdempotencyStore:
    def __init__(self):
        self._store: Dict[str, PaymentResult] = {}

    def exists(self, payment_id: str) -> bool:
        return payment_id in self._store

    def get(self, payment_id: str) -> PaymentResult:
        return self._store[payment_id]

    def save(self, result: PaymentResult) -> None:
        self._store[result.payment_id] = result
