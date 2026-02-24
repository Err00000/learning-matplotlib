import matplotlib.pyplot as plt

class Transaction:
    def __init__(self, category, amount, transaction_type):
        self.category = category
        self.amount = amount
        self.transaction_type = transaction_type

class PersonalBudgetTracker:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def generate_summary(self):
        summary = {}
        for transaction in self.transactions:
            if transaction.category not in summary:
                summary[transaction.category] = 0
            summary[transaction.category] += transaction.amount
        return summary

    def plot_spending(self):
        summary = self.generate_summary()
        categories = list(summary.keys())
        amounts = [summary[category] for category in categories]

        plt.pie(amounts, labels=categories, autopct='%1.1f%%')
        plt.title("Spending by Category")
        plt.show()

if __name__ == "__main__":
    tracker = PersonalBudgetTracker()

    while True:
        print("Enter a new transaction or type 'summary' to generate a summary.")
        user_input = input("Enter category, amount, and type (income/expense), separated by commas: ")

        if user_input == "summary":
            break

        try:
            category, amount, transaction_type = user_input.split(',')
            transaction = Transaction(category.strip(), float(amount.strip()), transaction_type.strip())
            tracker.add_transaction(transaction)
        except ValueError:
            print("Invalid input. Please try again.")

    tracker.plot_spending()