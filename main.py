from models import PaymentRequest
from payment_flow import PaymentService


def main():
    service = PaymentService()

    request = PaymentRequest("pay_123", 500.0)

    result1 = service.process_payment(request)
    print(result1)

    # Same request again (idempotency)
    result2 = service.process_payment(request)
    print(result2)


if __name__ == "__main__":
    main()
