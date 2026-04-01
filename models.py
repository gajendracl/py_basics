class Trade:
    def __init__(self, buy, sell):
        self.buy = buy
        self.sell = sell
        self.profit = sell - buy
        self.percentage = (self.profit / buy) * 100 if buy != 0 else 0

    def is_profit(self):
        return self.profit > 0

    def is_loss(self):
        return self.profit < 0

    def to_dict(self):
        return {
            "buy": self.buy,
            "sell": self.sell,
            "profit": self.profit,
            "percentage": self.percentage
        }

    def __str__(self):
        return (
            f"Buy: {self.buy}, "
            f"Sell: {self.sell}, "
            f"Profit: {self.profit:.2f}, "
            f"Percentage: {self.percentage:.2f}%"
        )

    @staticmethod
    def from_dict(data):
        return Trade(data["buy"], data["sell"])
