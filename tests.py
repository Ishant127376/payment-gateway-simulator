from models import PaymentRequest, PaymentState
from payment_flow import PaymentService


def test_idempotency():
    service = PaymentService()
    req = PaymentRequest("pay_test_1", 100)

    r1 = service.process_payment(req)
    r2 = service.process_payment(req)

    assert r1 == r2
    print("✅ Idempotency test passed")


def test_multiple_payments():
    service = PaymentService()

    r1 = service.process_payment(PaymentRequest("pay_a", 100))
    r2 = service.process_payment(PaymentRequest("pay_b", 200))

    assert r1.payment_id != r2.payment_id
    print("✅ Multiple payments test passed")


def test_failure_handling():
    # Force 100% failure
    service = PaymentService(failure_rate=1.0)

    result = service.process_payment(PaymentRequest("pay_fail_test", 50))

    assert result.state == PaymentState.FAILED
    print("✅ Failure handling test passed")



if __name__ == "__main__":
    test_idempotency()
    test_multiple_payments()
    test_failure_handling()
