import json
import os
#from trade_utils import calculate_profit, print_trade_summary
from analytics import (
    extract_profits,
    get_profitable_trades,
    get_losing_trades,
    calculate_total,
    calculate_win_rate,
    average,
    risk_reward_ratio
)
from models import Trade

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

        #profit, percent = calculate_profit(buy_price, sell_price)
        #print_trade_summary(profit, percent)

        trade = Trade(buy_price, sell_price) 
        trades.append(trade)

    with open("trades.json", "w") as file:
        #json.dump(trades,file,indent=4)
        json.dump([t.to_dict() for t in trades], file, indent=4)

    #List to store trades for manipulation
    if os.path.exists("trades.json"):
        with open("trades.json","r") as file:
            #loaded_trades = json.load(file)
            data = json.load(file)
            loaded_trades = [Trade.from_dict(d) for d in data]
    else:
        loaded_trades = []

    print("\nGlance of Trades\n")

    if not loaded_trades:
        print("\nNo valid trades entered.")
    else:
        for i, t in enumerate(loaded_trades, 1):
            print(f"\nTrade {i}")
            # print(f"Buy: {t.buy}")
            # print(f"Sell: {t.sell}")
            # print(f"Profit: {t.profit:.2f}")
            # print(f"Percentage: {t.percentage:.2f}%")
            print(t)
        
        all_trades = extract_profits(loaded_trades)
        profits = get_profitable_trades(loaded_trades)
        losses = get_losing_trades(loaded_trades)
        labels_pl = [ "P" if t.profit > 0 else "L" for t in loaded_trades]
        
        total = calculate_total(loaded_trades)
        win_rate = calculate_win_rate(loaded_trades)
        avg_profit = average(all_trades)
        avg_win = average(profits)
        avg_loss = average(losses)
        rr_ratio = risk_reward_ratio(profits, losses)

        best = max(profits) if profits else 0.0
        least = min(losses) if losses else 0.0

        print(f"\nAll trades : {all_trades}")
        print(f"Profit Trades : {profits}")
        print(f"Loss Trades: {losses}")
        print(f"Labels: P -> Profit , L -> Loss : {labels_pl}")
            
        print(f"\nSummary")
        print(f"\nTotal : {total:.2f}")
        print(f"\nBest Trade :  {best:.2f}")
        print(f"\nWorst Trade :  {least:.2f}")

        print(f"\nAdvanced Metrics")
        print(f"Win Rate : {win_rate:.2f}")
        print(f"Average Profit: {avg_profit:.2f}")
        print(f"Average Losing Trade: {avg_loss:.2f}")
        print(f"Average Winning Trade: {avg_win:.2f}")
        print(f"risk and reward ratio : {rr_ratio:.2f}")
        

        if total > 0:
            print(f"\nOverall Profit")
        elif total < 0:
            print(f"\nOverall Loss")
        else:
            print(f"\nBreak Even")


if __name__ == "__main__":
    main()