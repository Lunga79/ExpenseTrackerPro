import matplotlib.pyplot as plt


def show_chart(expense_data, total_spent, budget):

    if not expense_data:
        return

    categories = list(expense_data.keys())
    amounts = list(expense_data.values())

    plt.figure(figsize=(8, 5))

    plt.bar(categories, amounts)

    plt.axhline(
        y=budget,
        linestyle="--",
        label="Budget Limit"
    )

    plt.title("Expense Analytics")
    plt.xlabel("Expense Categories")
    plt.ylabel("Amount Spent")

    plt.legend()

    plt.tight_layout()

    plt.show()