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

    #Builder
    def create_employee(
    first_name: str,
    last_name: str,
    email: str,
    department: str,
    position: str,
    salary: float,
    start_date: str,
    manager_id: int = None,
    phone: str = None,
    address: str = None,
    emergency_contact: str = None,
    has_parking: bool = False,
    has_laptop: bool = False,
    has_vpn_access: bool = False,
    has_admin_rights: bool = False,
    office_location: str = None,
    contract_type: str = "permanent"
):
    """
    Create an employee record - current implementation with bad practices
    """
    employee = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "department": department,
        "position": position,
        "salary": salary,
        "start_date": start_date,
        "manager_id": manager_id,
        "phone": phone,
        "address": address,
        "emergency_contact": emergency_contact,
        "has_parking": has_parking,
        "has_laptop": has_laptop,
        "has_vpn_access": has_vpn_access,
        "has_admin_rights": has_admin_rights,
        "office_location": office_location,
        "contract_type": contract_type
    }

    # Validation scattered here
    if not first_name or not last_name:
        raise ValueError("Name is required")
    if not email or "@" not in email:
        raise ValueError("Valid email is required")
    if salary < 0:
        raise ValueError("Salary cannot be negative")

    return employee


# Usage - hard to read, easy to make mistakes
if __name__ == "__main__":
    # Developer with full access
    dev = create_employee(
        "John",
        "Doe",
        "john.doe@company.com",
        "Engineering",
        "Senior Developer",
        75000,
        "2024-01-15",
        None,
        "+33612345678",
        None,
        None,
        False,
        True,
        True,
        True,
        "Paris HQ",
        "permanent"
    )

    # Intern with minimal access
    intern = create_employee(
        "Jane",
        "Smith",
        "jane.smith@company.com",
        "Marketing",
        "Intern",
        15000,
        "2024-02-01",
        42,
        None,
        None,
        None,
        False,
        True,
        False,
        False,
        "Paris HQ",
        "internship"
    )

    print(dev)
    print(intern)

    # Singleton
    import json

# config.py
def load_config():
    """Load config from file - called everywhere in the codebase"""
    with open("config.json", "r") as f:
        return json.load(f)


# database.py
def connect_database():
    config = load_config()  # Loaded again
    db_host = config["database"]["host"]
    db_port = config["database"]["port"]
    print(f"Connecting to database at {db_host}:{db_port}")


# email_service.py
def send_email(to: str, subject: str):
    config = load_config()  # Loaded again
    smtp_host = config["email"]["smtp_host"]
    sender = config["email"]["sender"]
    print(f"Sending email from {sender} via {smtp_host}")


# payment_service.py
def process_payment(amount: float):
    config = load_config()  # Loaded again
    api_key = config["payment"]["api_key"]
    environment = config["payment"]["environment"]
    print(f"Processing {amount}€ in {environment} mode")


# app.py
def start_application():
    config = load_config()  # Loaded again
    app_name = config["app"]["name"]
    debug = config["app"]["debug"]
    print(f"Starting {app_name} (debug={debug})")


# Usage - config loaded 4 times for a single request
if __name__ == "__main__":
    start_application()
    connect_database()
    send_email("user@test.com", "Welcome")
    process_payment(99.99)