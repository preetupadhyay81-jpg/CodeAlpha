import os

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 320,
    "GOOG": 140
}

total_investment = 0
results = []

# Number of stocks to enter
n = int(input("How many stocks do you want to add? "))

for i in range(n):
    stock = input("\nEnter stock symbol: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock in stock_prices:
        value = stock_prices[stock] * quantity
        total_investment += value

        results.append([stock, quantity, stock_prices[stock], value])

        print(f"Investment in {stock}: ${value}")
    else:
        print("Stock not found in price dictionary.")

print("\n----- Portfolio Summary -----")
for item in results:
    print(
        f"Stock: {item[0]}, Qty: {item[1]}, "
        f"Price: ${item[2]}, Value: ${item[3]}"
    )

print(f"\nTotal Investment Value: ${total_investment}")

# Optional: Save to CSV file
save = input("\nSave results to CSV? (yes/no): ").lower()

if save == "yes":
    filename = "investment_tracker.csv"

    with open(filename, "w") as file:
        file.write("Stock,Quantity,Price,InvestmentValue\n")

        for item in results:
            file.write(
                f"{item[0]},{item[1]},{item[2]},{item[3]}\n"
            )

        file.write(f"\nTotal Investment,{total_investment}")

    print(f"Results saved to {os.path.abspath(filename)}")