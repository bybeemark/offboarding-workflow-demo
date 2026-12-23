from datetime import datetime

STATUS_DISABLED = "disabled"
STATUS_SKIPPED = "skipped"
STATUS_NOT_FOUND = "not_found"
STATUS_INVALID_RECORD = "invalid_record"
STATUS_INVALID_STATUS = "invalid_status"
STATUS_ALREADY_INACTIVE = "already_inactive"
STATUS_VERIFICATION_FAILED = "verification_failed"
STATUS_ERROR = "error"

VALID_PROCESS_STATUSES = {
    STATUS_DISABLED,
    STATUS_SKIPPED,
    STATUS_NOT_FOUND,
    STATUS_INVALID_RECORD,
    STATUS_INVALID_STATUS,
    STATUS_ALREADY_INACTIVE,
    STATUS_VERIFICATION_FAILED,
    STATUS_ERROR,
}


ticket = {
    "ticket_id": "sim-ticket-001",
    "user_id": "demo-user-001",
    "supervisor": "Demo Supervisor",
    "department": "Demo Department",
    "termination_authorized": True,
    "effective_at": "2026-11-08T10:00:00-07:00",
}


def validate_ticket(ticket):
    if not isinstance(ticket, dict):
        print("STOP: Invalid Ticket Format.")
        return False
    ticket_is_valid = True

    required_fields = ["ticket_id", "user_id", "supervisor", "department"]
    simulation_now = datetime.fromisoformat("2026-11-08T12:00:00-07:00")
    effective_at_text = ticket.get("effective_at")

    try:
        effective_at = datetime.fromisoformat(effective_at_text)
        if effective_at.utcoffset() is None:
            print("STOP: Effective time must include a timezone.")
            ticket_is_valid = False
        elif effective_at > simulation_now:
            print("STOP: Termination is scheduled for a future time.")
            ticket_is_valid = False

    except (TypeError, ValueError):
        print("STOP: Effective time is missing or invalid.")
        ticket_is_valid = False

    for field in required_fields:
        value = ticket.get(field)

        if not isinstance(value, str) or not value.strip():
            print("TICKET IS INCOMPLETE.")
            print("MISSING REQUIRED INFORMATION OR INVALID INFORMATION:", field)
            ticket_is_valid = False
    if ticket.get("termination_authorized") is not True:
        print("TERMINATION IS NOT AUTHORIZED")
        ticket_is_valid = False

    return ticket_is_valid


def create_action_plan(ticket_is_valid, systems):
    if ticket_is_valid:
        print("\nSIMULATED ACTION PLAN - no actual changes will be made")
        for system, process_function in systems.items():
            if process_function is None:
                print("Pending Implementation:", system)
            else:
                print("Ready for processing:", system)
    else:
        print("Cannot create action plan. Must review ticket.")


fake_directory_account = {"demo-user-001": {"display_name": "Demo Employee", "active": True}}

fake_application_account = {"demo-user-001": {"display_name": "Demo Employee", "active": True}}


def find_fake_directory_account(user_id):
    return fake_directory_account.get(user_id)


def find_fake_application_account(user_id):
    return fake_application_account.get(user_id)


def disable_fake_directory_account(account):
    account["active"] = False
    return account


def disable_fake_application_account(account):
    account["active"] = False
    return account


def verify_fake_directory_account_disabled(user_id):
    account = find_fake_directory_account(user_id)
    if not isinstance(account, dict):
        return False
    return account.get("active") is False


def verify_fake_application_account_disabled(user_id):
    account = find_fake_application_account(user_id)
    if not isinstance(account, dict):
        return False
    return account.get("active") is False


def process_directory_account(ticket, ticket_is_valid):
    if ticket_is_valid:
        account = find_fake_directory_account(ticket["user_id"])
        if account is None:
            print("STOP: No matching fictional directory account.")
            return STATUS_NOT_FOUND
        if not isinstance(account, dict):
            print("STOP: Invalid directory account record.")
            return STATUS_INVALID_RECORD
        else:
            if not isinstance(account.get("active"), bool):
                print("STOP: Invalid or missing directory account Status.")
                return STATUS_INVALID_STATUS
            print("\nFictional directory account found:")
            print("Name:", account.get("display_name", "Unknown"))
            print("Active:", account["active"])
            if account["active"] is True:
                print("Fictional directory account is eligible for disabling.")
                print("Disabling fictional directory account...")
                account = disable_fake_directory_account(account)
                print("Active after disabling.", account["active"])

                if verify_fake_directory_account_disabled(ticket["user_id"]):
                    print("VERIFIED: Fictional directory account is successfully verified.")
                    return STATUS_DISABLED
                else:
                    print("Error: Unable to verify account disabling.")
                    return STATUS_VERIFICATION_FAILED

            else:
                print("Fictional directory account is already inactive.")
                return STATUS_ALREADY_INACTIVE
    return STATUS_SKIPPED


def process_application_account(ticket, ticket_is_valid):
    if not ticket_is_valid:
        return STATUS_SKIPPED
    account = find_fake_application_account(ticket["user_id"])
    if account is None:
        print("No matching fictional application account.")
        return STATUS_NOT_FOUND
    if not isinstance(account, dict):
        print("STOP: Invalid application account record.")
        return STATUS_INVALID_RECORD
    if not isinstance(account.get("active"), bool):
        print("STOP: Invalid or missing application account status.")
        return STATUS_INVALID_STATUS
    if account["active"] is False:
        print("Fictional application account is already inactive.")
        return STATUS_ALREADY_INACTIVE
    print("Disabling Fictional application account...")
    account = disable_fake_application_account(account)
    print("Active after disabling:", account["active"])
    if verify_fake_application_account_disabled(ticket["user_id"]):
        print("Verified: Fictional application account is successfully disabled.")
        return STATUS_DISABLED

    print("Error: Unable to verify account disabling.")
    return STATUS_VERIFICATION_FAILED


def display_termination_summary(results):
    print("\n--- Termination Summary ---")
    for system, result in results.items():
        print(f'{system}: {result["status"]}'
              f' (Verification: {result["verification_status"]})')


def execute_system(system, process_function, ticket, ticket_is_valid):
    if not ticket_is_valid:
        return {
            "status": STATUS_SKIPPED,
            "exception_type": None,
            "exception_message": None,
            'verification_status': 'not_checked',
        }

    try:
        status = process_function(ticket, ticket_is_valid)
        if not isinstance(status, str) or status not in VALID_PROCESS_STATUSES:
            raise ValueError(f"Invalid process status returned: {status}")
        if status in {STATUS_DISABLED, STATUS_ALREADY_INACTIVE}:
            verification_status = "verified_inactive"
        elif status == STATUS_VERIFICATION_FAILED:
            verification_status = "failed"
        else:
            verification_status = "not_checked"

        return {
            "status": status,
            "exception_type": None,
            "exception_message": None,
            "verification_status": verification_status,
        }
    except Exception as error:
        print(f"Error: {system} processing failed:", type(error).__name__, error)
        return {
            "status": STATUS_ERROR,
            "exception_type": type(error).__name__,
            "exception_message": str(error),
            "verification_status": "unknown",
        }


def main():
    ticket_is_valid = validate_ticket(ticket)
    if ticket_is_valid:
        ticket["user_id"] = ticket["user_id"].strip()

    if ticket_is_valid:
        print("****Fictional Simulation Only****\n")
        print(ticket)
        print("Ticket:", ticket["ticket_id"])
        print("User ID:", ticket["user_id"])
        print("Supervisor:", ticket["supervisor"])
        print("Department:", ticket["department"])

    systems = {
        "directory": process_directory_account,
        "application": process_application_account,
        "communications": None,
        "physical access": None,
    }

    create_action_plan(ticket_is_valid, systems)

    results = {}
    for system, process_function in systems.items():
        if process_function is None:
            continue

        results[system] = execute_system(
            system, process_function, ticket, ticket_is_valid
        )

    display_termination_summary(results)


if __name__ == "__main__":
    main()
