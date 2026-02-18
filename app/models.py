class Transaction:
    def __init__(self, date, t_type, category, amount, note=""):
        self.date = date
        self.type = t_type
        self.category = category
        self.amount = amount
        self.note = note
