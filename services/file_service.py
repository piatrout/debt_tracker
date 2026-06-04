import json
import os
from models.person import Person
from models.debt import Debt
from models.wish_item import WishItem
from utils.decorators import log_action

# Base directory of the project (one level up from services/)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class FileService:
    def __init__(self, filepath: str = None):
        self.filepath = filepath or os.path.join(BASE_DIR, "data", "debts.json")

    @log_action
    def save(self, service) -> None:
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
        data = {
            "people": list(service.people.keys()),
            "debts": [
                {
                    "lender": d.lender,
                    "borrower": d.borrower,
                    "amount": d.amount,
                    "description": d.description,
                    "date": str(d.date),
                }
                for d in service.debts
            ],
            "wishes": {
                name: [
                    {"item": w.item, "price": w.price, "quantity": w.quantity}
                    for w in person.wishes
                ]
                for name, person in service.people.items()
            },
        }
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"  Data saved to '{self.filepath}'.")

    def load(self, service) -> None:
        if not os.path.exists(self.filepath):
            return
        with open(self.filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Load directly (bypassing decorator to avoid log spam on startup)
        for name in data.get("people", []):
            service.people[name] = Person(name)

        for d in data.get("debts", []):
            service.debts.append(
                Debt(d["lender"], d["borrower"], d["amount"], d["description"])
            )

        for name, wishes in data.get("wishes", {}).items():
            if name in service.people:
                for w in wishes:
                    service.people[name].wishes.append(
                        WishItem(w["item"], w["price"], w["quantity"])
                    )