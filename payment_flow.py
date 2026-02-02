import random
import logging
from models import PaymentRequest, PaymentResult, PaymentState
from idempotency import IdempotencyStore
from retry import retry

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


class PaymentService:
    def __init__(self, failure_rate: float = 0.3):
        self.idempotency_store = IdempotencyStore()
        self.failure_rate = failure_rate

    def authenticate(self) -> None:
        if random.random() < self.failure_rate:
            raise Exception("Authentication failed")


    def process_payment(self, request: PaymentRequest) -> PaymentResult:
        logging.info(f"Received payment: {request.payment_id}")

        # Idempotency check
        if self.idempotency_store.exists(request.payment_id):
            logging.info(f"Idempotent hit for {request.payment_id}")
            return self.idempotency_store.get(request.payment_id)

        try:
            retry(self.authenticate)

            result = PaymentResult(
                payment_id=request.payment_id,
                state=PaymentState.SUCCESS,
                message="Payment processed successfully"
            )
            logging.info(f"Payment SUCCESS for {request.payment_id}")

        except Exception as e:
            result = PaymentResult(
                payment_id=request.payment_id,
                state=PaymentState.FAILED,
                message=str(e)
            )
            logging.error(f"Payment FAILED for {request.payment_id}")

        self.idempotency_store.save(result)
        return result
