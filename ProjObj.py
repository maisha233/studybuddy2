class Assignment:
    def __init__(self, title, due_date, completed=False):
        self.title = title
        self.due_date = due_date
        self.completed = completed

    def mark_complete(self):
        self.completed = True

    def __str__(self):
        status = "Done" if self.completed else "Pending"
        return f"{self.title} (due {self.due_date}) - {status}"