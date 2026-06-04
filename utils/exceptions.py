class DebtTrackerError(Exception):
    """Base exception for Debt Tracker application."""
    pass


class PersonNotFoundError(DebtTrackerError):
    def __init__(self, name):
        super().__init__(f"Person '{name}' not found. Add them first.")
        self.name = name


class PersonAlreadyExistsError(DebtTrackerError):
    def __init__(self, name):
        super().__init__(f"Person '{name}' already exists.")
        self.name = name


class InvalidAmountError(DebtTrackerError):
    def __init__(self, value):
        super().__init__(f"Invalid amount: '{value}'. Must be a positive number.")
        self.value = value


class InvalidNameError(DebtTrackerError):
    def __init__(self, name):
        super().__init__(f"Invalid name: '{name}'. Only letters allowed (min 2 chars).")
        self.name = name
