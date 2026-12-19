
# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 400,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("===================================")
print("       STOCK PORTFOLIO TRACKER")
print("===================================")

print("\nAvailable Stocks:")

for stock, price in stock_prices.items():
    print(stock, "- $", price)

while True:

    stock_name = input(
        "\nEnter stock name (or 'done' to finish): "
    ).upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    price = stock_prices[stock_name]

    investment = price * quantity

    portfolio.append({
        "Stock": stock_name,
        "Price": price,
        "Quantity": quantity,
        "Total": investment
    })

    total_investment += investment

    print("\nStock added successfully!")
    print("Stock Name:", stock_name)
    print("Stock Price:", price)
    print("Quantity:", quantity)
    print("Investment:", investment)

# Display Portfolio Summary

print("\n===================================")
print("          PORTFOLIO SUMMARY")
print("===================================")

if len(portfolio) == 0:

    print("No stocks added.")

else:

    for item in portfolio:

        print(
            item["Stock"],
            "| Price:", item["Price"],
            "| Quantity:", item["Quantity"],
            "| Total:", item["Total"]
        )

    print("\nTotal Investment: $", total_investment)

    # Save portfolio to CSV file

    save = input(
        "\nDo you want to save the result? (yes/no): "
    ).lower()

    if save == "yes":

        import csv

        with open("portfolio.csv", "w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "Stock",
                    "Price",
                    "Quantity",
                    "Total"
                ]
            )

            writer.writeheader()
            writer.writerows(portfolio)

        print("\nPortfolio saved successfully!")

print("\nThank you for using Stock Portfolio Tracker!")
