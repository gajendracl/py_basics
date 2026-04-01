def extract_profits(trades):
    return [t.profit for t in trades]


def get_profitable_trades(trades):
    return [t.profit for t in trades if t.profit > 0]


def get_losing_trades(trades):
    return [t.profit for t in trades if t.profit < 0]


def calculate_total(trades):
    return sum(t.profit for t in trades)


def calculate_win_rate(trades):
    """Return total profit across all trades."""
    if not trades:
        return 0
    
    wins = sum(1 for t in trades if t.profit > 0)
    return (wins / len(trades)) * 100


def average(values):
    if not values:
        return 0
    return sum(values) / len(values)


def risk_reward_ratio(profits, losses):
    if not profits or not losses:
        return 0

    avg_profit = average(profits)
    avg_loss = abs(average(losses))

    return avg_profit / avg_loss if avg_loss else 0
