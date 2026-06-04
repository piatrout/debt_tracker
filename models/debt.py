from datetime import date


class Debt:
    def __init__(self, lender, borrower, amount, description="No description"):
        self.lender = lender
        self.borrower = borrower
        self.amount = amount
        self.description = description
        self.date = date.today()
