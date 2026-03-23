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