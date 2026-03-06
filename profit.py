trades = []

def calculate_profit(buy_price, sell_price):
    profit = sell_price - buy_price
    profit_percent = (profit / buy_price) * 100
    return profit, profit_percent  

def print_trade_summary(profit, profit_percent):
    print(f"Profit amount: {profit:.2f}")
    print(f"Profit percentage: {profit_percent:.2f}%")
    if profit > 0:
        print("Profit made")
    elif profit < 0:
        print("Loss occurred")
    else:
        print("No profit no loss")

for i in range(3):
    print(f"\nTrade {i + 1}")
    try:
        buy_price = float(input("Enter buy price: "))
    except ValueError:
        print("Invalid Input. Enter a valid number")
        continue

    if buy_price <= 0:
        print("Enter valid buy price greater than 0")
        continue
    try:
        sell_price = float(input("Enter sell price: "))
    except ValueError:
        print("Invalid Input. Enter a valid number")
        continue

    profit, percent = calculate_profit(buy_price, sell_price)
    print_trade_summary(profit, percent)

    trade = {
        "buy": buy_price,
        "sell": sell_price,
        "profit": profit,
        "percentage": percent
    }
    trades.append(trade)

with open("trades.txt", "a") as file:
    for t in trades:
        line = f"{t['buy']},{t['sell']},{t['profit']:.2f},{t['percentage']:.2f}\n"
        file.write(line)

# with open("trades.txt", "r") as file:
#     for line in file:
#         print(line.strip())

#List to store trades for manipulation
loaded_trades = []
with open("trades.txt","r") as file:
    for line in file:
        try:
            buy, sell, profit, percent = line.strip().split(",")
        except ValueError:
            continue
        trade = {
            "buy": float(buy),
            "sell":float(sell),
            "profit":float(profit),
            "percentage":float(percent)
        }
        loaded_trades.append(trade)

print("\nGlance of Trades\n")

if len(loaded_trades) == 0:
    print("\nNo valid trades entered.")
else:
    for i, t in enumerate(loaded_trades, 1):
        print(f"\nTrade {i}")
        print(f"Buy: {t['buy']}")
        print(f"Sell: {t['sell']}")
        print(f"Profit: {t['profit']:.2f}")
        print(f"Percentage: {t['percentage']:.2f}%")

        total = sum(trade["profit"] for trade in loaded_trades)
        print(f"\nSummary")
        print(f"\nTotal : {total:.2f}")
        print(f"\nBest Trade :  {max(trade['profit'] for trade in loaded_trades):.2f}")
        print(f"\nWorst Trade :  {min(trade['profit'] for trade in loaded_trades):.2f}")

        if total > 0:
                print(f"\nOverall Profit")
        elif total < 0:
            print(f"\nOverall Loss")
        else:
            print(f"\nBreak Even")
        