profits = []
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
    
    profits.append(profit)

if len(profits) == 0:
    print("\nNo valid trades entered.")
else:
    total = sum(profits)
    print(f"\nSummary")
    print(f"\nTotal : {total:.2f}")
    print(f"\nBest Trade :  {max(profits)}")
    print(f"\nWorst Trade :  {min(profits)}")

    if total > 0:
            print(f"\nOverall Profit")
    elif total < 0:
        print(f"\nOverall Loss")
    else:
        print(f"\nBreak Even")
        