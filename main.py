import os
from services.debt_service import DebtService
from services.file_service import FileService
from utils.validators import validate_name, validate_amount
from utils.exceptions import (
    DebtTrackerError,
    PersonNotFoundError,
    PersonAlreadyExistsError,
    InvalidNameError,
    InvalidAmountError,
)


def clear_screen():
    """Clears the terminal on Windows/Linux/Mac."""
    os.system("cls" if os.name == "nt" else "clear")


def print_menu():
    print("\n=== Debt Tracker ===")
    print("1. Add person")
    print("2. Add debt")
    print("3. Show balance")
    print("4. Show all debts (sorted by amount)")
    print("5. Add wish item for a person")
    print("6. Show affordable wishes (by debt)")
    print("7. List all people")
    print("0. Save & Exit")
    print("====================")


def handle_add_person(service: DebtService) -> None: #annotation, type hint, service is an object of DebtService
    try:
        name = validate_name(input("Name (letters only, min 2 chars): ").strip())
        service.add_person(name)
    except (InvalidNameError, PersonAlreadyExistsError, DebtTrackerError) as e:
        print(f"[error] {e}")


def handle_add_debt(service: DebtService) -> None:
    try:
        lender = validate_name(input("Lender name: ").strip())
        borrower = validate_name(input("Borrower name: ").strip())
        amount = validate_amount(input("Amount: ").strip())
        description = input("Description (Enter to skip): ").strip() or "No description"
        service.add_debt(lender, borrower, amount, description)
    except (InvalidNameError, InvalidAmountError, PersonNotFoundError, DebtTrackerError) as e:
        print(f"[error] {e}")


def handle_show_balance(service: DebtService) -> None:
    balance = service.get_balance()
    if not balance:
        print("No people added yet.")
        return
    print("\n--- Balance ---")
    for name, amount in balance.items():
        sign = "+" if amount >= 0 else ""
        print(f"  {name}: {sign}{amount:.2f}")


def handle_show_debts(service: DebtService) -> None:
    debts = service.get_debts_sorted()
    if not debts:
        print("No debts recorded yet.")
        return
    print("\n--- All Debts (sorted by amount) ---")
    for d in debts:
        print(f"  {d.lender} → {d.borrower}: {d.amount:.2f} | {d.description} | {d.date}")


def handle_add_wish(service: DebtService) -> None:
    try:
        name = validate_name(input("Person name: ").strip())
        item = input("Wish item name: ").strip()
        price = validate_amount(input("Price: ").strip())
        qty_input = input("Quantity (default 1): ").strip()
        quantity = int(qty_input) if qty_input.isdigit() else 1
        service.add_wish(name, item, price, quantity)
    except (InvalidNameError, InvalidAmountError, PersonNotFoundError, DebtTrackerError) as e:
        print(f"[error] {e}")


def handle_show_wishes(service: DebtService) -> None:
    try:
        lender = validate_name(input("Lender name: ").strip())
        borrower = validate_name(input("Borrower name: ").strip())
        wishes = service.get_wishes_for_debt(lender, borrower)
        if not wishes:
            print(f"No wishes affordable by {borrower}'s debt to {lender}.")
        else:
            print(f"\n--- {lender}'s wishes affordable by {borrower} ---")
            for w in wishes:
                print(f"  {w.item}: {w.price:.2f} (qty: {w.quantity})")
    except (InvalidNameError, PersonNotFoundError, DebtTrackerError) as e:
        print(f"[error] {e}")


def handle_list_people(service: DebtService) -> None:
    people = service.list_people()
    if not people:
        print("No people added yet.")
    else:
        print("\n--- People ---")
        for p in people:
            print(f"  - {p}")


def main():
    service = DebtService()
    file_service = FileService()
    file_service.load(service)
    clear_screen()

    handlers = {
        "1": handle_add_person,
        "2": handle_add_debt,
        "3": handle_show_balance,
        "4": handle_show_debts,
        "5": handle_add_wish,
        "6": handle_show_wishes,
        "7": handle_list_people,
    }

    while True:
        print_menu()
        choice = input("Choose: ").strip()

        if choice == "0":
            file_service.save(service)
            print("Goodbye!")
            break
        elif choice in handlers:
            clear_screen()
            handlers[choice](service)
        else:
            clear_screen()
            print("[error] Invalid choice. Please enter a number from the menu.")


main()
