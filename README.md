# Payment Gateway Flow Simulator

A backend-focused Python project that simulates a payment gateway flow with an emphasis on **idempotency**, **retry handling**, **failure management**, and **deterministic business logic**.

This project is intentionally UI-free and validates correctness using logs and automated test cases, similar to real-world payment systems.

---

## Features

- Idempotent payment processing (prevents duplicate execution)
- Retry mechanism for transient authentication failures
- Deterministic failure handling for reliable testing
- Immutable domain models
- Structured logging for observability
- Automated test cases

---

## Payment Flow

Request Received
↓
Idempotency Check
↓
Authentication (with retries)
↓
SUCCESS / FAILED
↓
Result Cached & Returned


---

## Project Structure


payment-gateway-simulator/
├── main.py
├── models.py
├── payment_flow.py
├── idempotency.py
├── retry.py
├── tests.py
└── README.md


---

## Run the Project

```bash
python main.py

