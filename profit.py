total_profit = 0
for i in range(3):
    print(f"\nTrade {i + 1}")
    buy_price = float(input("Enter buy price: "))

    if buy_price <= 0:
        print("Enter valid buy price greater than 0")
        continue

    sell_price = float(input("Enter sell price: "))

    profit = sell_price - buy_price
    profit_percent = (profit / buy_price) * 100

    print(f"Profit amount: {profit:.2f}")
    print(f"Profit percentage: {profit_percent:.2f}%")

    if profit > 0:
        print("Profit made")
    elif profit < 0:
        print("Loss occurred")
    else:
        print("No profit no loss")
    total_profit += profit

print("\nSummary")
print(f"Total Profit: {total_profit:.2f}")

if total_profit > 0:
        print("Overall Profit")
elif total_profit < 0:
    print("Overall Loss")
else:
    print("Break Even")
    