

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
    "NVDA": 135,
    "META": 500
}

def display_stocks():

    print("\n========== AVAILABLE STOCKS ==========")

    print("{:<15} {:<15}".format("Stock Name", "Price"))

    for stock, price in stock_prices.items():
        print("{:<15} ${:<15}".format(stock, price))

    print("======================================")

def calculate_investment(portfolio):

    total_investment = 0

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]

        investment = price * quantity

        total_investment += investment

    return total_investment

def main():

    portfolio = {}

    print("\n======================================")
    print("       STOCK PORTFOLIO TRACKER")
    print("======================================")

    # Take stock information from the user
    while True:

        display_stocks()

        stock = input("\nEnter stock symbol: ").upper().strip()

        # Check whether stock exists
        if stock not in stock_prices:
            print("Invalid stock symbol! Please try again.")
            continue

        # Get stock quantity
        try:

            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

        except ValueError:

            print("Please enter a valid whole number.")
            continue

        # Add stock to portfolio
        if stock in portfolio:
            portfolio[stock] += quantity

        else:
            portfolio[stock] = quantity

        print(f"\n{quantity} shares of {stock} added successfully!")

        # Ask whether user wants to continue
        choice = input(
            "\nDo you want to add another stock? (yes/no): "
        ).lower().strip()

        if choice != "yes":
            break

    print("\n========== PORTFOLIO SUMMARY ==========")

    print("{:<15} {:<12} {:<15} {:<15}".format(
        "Stock", "Quantity", "Price", "Investment"
    ))

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]

        investment = price * quantity

        print("{:<15} {:<12} ${:<14} ${:<14}".format(
            stock, quantity, price, investment
        ))

    total = calculate_investment(portfolio)

    print("---------------------------------------")
    print(f"Total Investment Value: ${total}")
    print("=======================================")

    save_choice = input(
        "\nDo you want to save this report? (yes/no): "
    ).lower().strip()

    if save_choice == "yes":

        with open("portfolio_report.txt", "w") as file:

            file.write("STOCK PORTFOLIO TRACKER REPORT\n")
            file.write("================================\n")

            for stock, quantity in portfolio.items():

                price = stock_prices[stock]

                investment = price * quantity

                file.write(
                    f"{stock} | Quantity: {quantity} | "
                    f"Price: ${price} | Investment: ${investment}\n"
                )

            file.write(f"\nTotal Investment: ${total}")

        print("\nReport saved successfully as portfolio_report.txt")

    print("\nThank you for using Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()
