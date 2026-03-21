import json
import os
from trade_utils import calculate_profit, print_trade_summary

def main():
    trades = []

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

    with open("trades.json", "w") as file:
        json.dump(trades,file,indent=4)

    #List to store trades for manipulation
    if os.path.exists("trades.json"):
        with open("trades.json","r") as file:
            loaded_trades = json.load(file)
    else:
        loaded_trades = []

    print("\nGlance of Trades\n")

    if not loaded_trades:
        print("\nNo valid trades entered.")
    else:
        for i, t in enumerate(loaded_trades, 1):
            print(f"\nTrade {i}")
            print(f"Buy: {t['buy']}")
            print(f"Sell: {t['sell']}")
            print(f"Profit: {t['profit']:.2f}")
            print(f"Percentage: {t['percentage']:.2f}%")
        
        overall_trades = [ trade['profit'] for trade in loaded_trades ]
        profits = [ trade['profit'] for trade in loaded_trades if trade['profit'] > 0 ]
        losses = [ trade['profit'] for trade in loaded_trades if trade['profit'] < 0 ]
        labels_pl = [ "P" if trade['profit'] > 0 else "L" for trade in loaded_trades]

        total = sum(trade["profit"] for trade in loaded_trades)

        print(f"All trades : {overall_trades}")
        print(f"Profit Trades : {profits}")
        print(f"Loss Trades: {loss}")
        print(f"Labels: P -> Profit , L -> Loss : {labels_pl}")
            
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
        
        win_rate = (len(profits) / len(loaded_trades)) * 100
        print(f"Win Rate: {win_rate:.2f}%")

        avg_profit = sum(overall_trades) / len(overall_trades)
        print(f"Average Profit: {avg_profit:.2f}")

        if profits:
            avg_win = sum(profits) / len(profits)
            print(f"Average Winning Trade: {avg_win:.2f}")
        
        if losses:
            avg_loss = sum(losses) / len(losses)
            print(f"Average Losing Trade: {avg_loss:.2f}")

if __name__ == "__main__":
    main()