from ..BaseAlgorithm import BaseAlgorithm

class MomentumCrossoverAlgorithm(BaseAlgorithm):
    """
    Moving Average Crossover Strategy.
    Buy when short MA crosses above long MA (golden cross).
    Sell when short MA crosses below long MA (death cross).
    Classic momentum-following strategy.
    """

    def __init__(self, balance: float,
                 short_window: int = 20,
                 long_window: int = 50,
                 fee_rate_bps: float = 0.0,
                 slippage_rate_bps: float = 0.0):
        self.balance = float(balance)
        self.short_window = int(short_window)
        self.long_window = int(long_window)
        self.fee = float(fee_rate_bps) / 10_000.0
        self.slip = float(slippage_rate_bps) / 10_000.0

    def _sma(self, prices, window: int) -> float:
        """Calculate simple moving average of last `window` prices."""
        if len(prices) < window:
            return sum(prices) / len(prices)
        return sum(prices[-window:]) / window

    def run(self, prices) -> float:
        if not prices or len(prices) < self.long_window:
            raise ValueError(f"Need at least {self.long_window} prices.")

        cash, shares = self.balance, 0.0
        prev_short_above = None

        for i in range(self.long_window, len(prices)):
            price_slice = prices[:i+1]
            px = float(prices[i])

            short_ma = self._sma(price_slice, self.short_window)
            long_ma = self._sma(price_slice, self.long_window)

            short_above = short_ma > long_ma

            # detect crossover
            if prev_short_above is not None:
                # golden cross: short MA crosses above long MA -> BUY
                if short_above and not prev_short_above and cash > 0:
                    buy_px = px * (1 + self.slip)
                    qty = cash / buy_px
                    cost = qty * buy_px
                    fee = cost * self.fee
                    if qty > 0 and cost + fee <= cash:
                        cash -= cost + fee
                        shares += qty

                # death cross: short MA crosses below long MA -> SELL
                elif not short_above and prev_short_above and shares > 0:
                    sell_px = px * (1 - self.slip)
                    proceeds = shares * sell_px
                    fee = proceeds * self.fee
                    cash += proceeds - fee
                    shares = 0.0

            prev_short_above = short_above

        return cash + shares * float(prices[-1])
