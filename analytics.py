def extract_profits(trades):
    return [t["profit"] for t in trades]


def get_profitable_trades(trades):
    return [t["profit"] for t in trades if t["profit"] > 0]


def get_losing_trades(trades):
    return [t["profit"] for t in trades if t["profit"] < 0]


def calculate_total(trades):
    return sum(t["profit"] for t in trades)


def calculate_win_rate(trades):
    if not trades:
        return 0
    
    wins = sum(1 for t in trades if t["profit"] > 0)
    return (wins / len(trades)) * 100


def average_profit(profits):
    if not profits:
        return 0
    return sum(profits) / len(profits)


def risk_reward_ratio(profits, losses):
    if not losses:
        return 0
    
    avg_profit = average_profit(profits)
    avg_loss = abs(average_profit(losses))
    
    if avg_loss == 0:
        return 0
    
    return avg_profit / avg_loss