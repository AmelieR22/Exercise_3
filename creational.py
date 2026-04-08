#Creational Pattern

def process_payment(payment_type: str, amount: float, details: dict):
    """
    Process a payment - current implementation with bad practices
    """
    if payment_type == "credit_card":
        card_number = details.get("card_number")
        expiry = details.get("expiry")
        cvv = details.get("cvv")

        if not card_number or len(card_number) != 16:
            return {"success": False, "error": "Invalid card number"}
        if not cvv or len(cvv) != 3:
            return {"success": False, "error": "Invalid CVV"}

        # Simulate processing
        fee = amount * 0.029  # 2.9% fee
        total = amount + fee
        return {"success": True, "method": "credit_card", "amount": total, "fee": fee}

    elif payment_type == "bank_transfer":
        iban = details.get("iban")
        bic = details.get("bic")

        if not iban or len(iban) < 15:
            return {"success": False, "error": "Invalid IBAN"}

        # Simulate processing
        fee = 1.50  # flat fee
        total = amount + fee
        return {"success": True, "method": "bank_transfer", "amount": total, "fee": fee}

    elif payment_type == "paypal":
        email = details.get("email")

        if not email or "@" not in email:
            return {"success": False, "error": "Invalid PayPal email"}

        # Simulate processing
        fee = amount * 0.034 + 0.30  # 3.4% + 0.30€
        total = amount + fee
        return {"success": True, "method": "paypal", "amount": total, "fee": fee}

    else:
        return {"success": False, "error": f"Unknown payment type: {payment_type}"}


# Usage
if __name__ == "__main__":
    # Test credit card
    result = process_payment("credit_card", 100.0, {
        "card_number": "1234567890123456",
        "expiry": "12/25",
        "cvv": "123"
    })
    print(result)

    # Test bank transfer
    result = process_payment("bank_transfer", 100.0, {
        "iban": "FR7630006000011234567890189",
        "bic": "BNPAFRPP"
    })
    print(result)