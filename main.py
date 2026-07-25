def create_spend_chart(categories):
    title = "Percentage spent by category\n"

    spent = []
    total = 0

    for category in categories:
        amount = 0
        for item in category.ledger:
            if item["amount"] < 0:
                amount += -item["amount"]
        spent.append(amount)
        total += amount

    percentages = []
    for amount in spent:
        percentages.append(int((amount / total) * 10) * 10)

    chart = title

    for i in range(100, -1, -10):
        chart += f"{i:>3}|"
        for percent in percentages:
            if percent >= i:
                chart += " o "
            else:
                chart += "   "
        chart += " \n"

    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    longest = max(len(category.name) for category in categories)

    for i in range(longest):
        chart += "     "
        for category in categories:
            if i < len(category.name):
                chart += category.name[i] + "  "
            else:
                chart += "   "
        if i != longest - 1:
            chart += "\n"

    return chart