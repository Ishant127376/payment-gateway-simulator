from dataclasses import dataclass
from enum import Enum


class PaymentState(Enum):
    INITIATED = "INITIATED"
    AUTHENTICATED = "AUTHENTICATED"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"


@dataclass(frozen=True)
class PaymentRequest:
    payment_id: str
    amount: float


@dataclass(frozen=True)
class PaymentResult:
    payment_id: str
    state: PaymentState
    message: str
