from models.person import Person
from models.debt import Debt
from models.wish_item import WishItem
from utils.decorators import log_action
from utils.exceptions import PersonNotFoundError, PersonAlreadyExistsError


class DebtService:
    def __init__(self):
        self.people = {}
        self.debts = []

    @log_action
    def add_person(self, name: str) -> None:
        if name in self.people:
            raise PersonAlreadyExistsError(name)
        self.people[name] = Person(name)
        print(f"  Person '{name}' added successfully.")

    @log_action
    def add_debt(self, lender: str, borrower: str, amount: float, description: str = "No description") -> None:
        if lender not in self.people:
            raise PersonNotFoundError(lender)
        if borrower not in self.people:
            raise PersonNotFoundError(borrower)
        self.debts.append(Debt(lender, borrower, amount, description))
        print(f"  {lender} lent {amount:.2f} to {borrower}.")

    def get_balance(self) -> dict:
        balance = {name: 0.0 for name in self.people}
        for debt in self.debts:
            balance[debt.lender] += debt.amount
            balance[debt.borrower] -= debt.amount
        return balance

    def get_debts_sorted(self) -> list:
        #Returns debts sorted by amount descending
        return sorted(self.debts, key=lambda d: d.amount, reverse=True)

    @log_action
    def add_wish(self, person_name: str, item: str, price: float, quantity: int = 1) -> None:
        if person_name not in self.people:
            raise PersonNotFoundError(person_name)
        self.people[person_name].wishes.append(WishItem(item, price, quantity))
        print(f"  Wish '{item}' added for {person_name}.")

    def get_wishes_for_debt(self, lender: str, borrower: str) -> list:
        #Returns lender's wishes that are affordable given borrower's total debt
        if lender not in self.people:
            raise PersonNotFoundError(lender)
        if borrower not in self.people:
            raise PersonNotFoundError(borrower)
        total = sum(d.amount for d in self.debts
                    if d.lender == lender and d.borrower == borrower)
        return [wish for wish in self.people[lender].wishes if wish.price <= total]

    def list_people(self) -> list:
        return list(self.people.keys())
