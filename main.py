'''
Author - Ken Cou
Algorithmic Trade Algorithm
'''

from BackTest.BuyHold.BuyHold import BuyHold
from BackTest.TrailingStopLoss.TrailingStopLoss import TrailingStopLoss
from BackTest.GridTrading.GridTrading import GridTrading
from BackTest.MomentumCrossover.MomentumCrossover import MomentumCrossover

def _pp(a, b):
    # percent gain from a -> b
    return (b - a) / a * 100.0 if a else 0.0

def _fmt(v):  # money
    return f"${v:,.2f}"

def _fmtp(p):  # percent
    sign = "+" if p >= 0 else ""
    return f"{sign}{p:.2f}%"

if __name__ == "__main__":
    tickers = [ "AMD", "NVDA", "TSLA", "AAPL", "MSFT", "GOOGL", "AMZN", "META"]
    balance = 10_000

    buyHold = BuyHold(tickers, balance)
    tsl = TrailingStopLoss(tickers, balance)
    gt = GridTrading(tickers, balance)
    mc = MomentumCrossover(tickers, balance)

    bh_vals = buyHold.get_profits()
    tsl_vals = tsl.get_profits()
    gt_vals  = gt.get_profits()
    mc_vals  = mc.get_profits()

    # header
    print("\n=== Strategy Comparison vs Buy&Hold ===")
    print("BH = Buy&Hold, TSL = Trailing Stop Loss, Grid = Grid Trading, MC = Momentum Crossover")
    print(f"{'Ticker':6}  {'Buy&Hold':>12}  {'TSL':>12}  {'Δ TSL':>10}  {'Grid':>12}  {'Δ Grid':>10}  {'MC':>12}  {'Δ MC':>10}")
    print("-" * 100)

    # rows
    tot_bh = tot_tsl = tot_gt = tot_mc = 0.0
    for tk, bh, tslv, gtv, mcv in zip(tickers, bh_vals, tsl_vals, gt_vals, mc_vals):
        d_tsl = tslv - bh
        d_gt  = gtv  - bh
        d_mc  = mcv  - bh
        print(f"{tk:6}  {_fmt(bh):>12}  {_fmt(tslv):>12}  {_fmtp(_pp(bh, tslv)):>10}  "
              f"{_fmt(gtv):>12}  {_fmtp(_pp(bh, gtv)):>10}  "
              f"{_fmt(mcv):>12}  {_fmtp(_pp(bh, mcv)):>10}")
        tot_bh  += bh
        tot_tsl += tslv
        tot_gt  += gtv
        tot_mc  += mcv

    # totals
    print("-" * 100)
    d_tsl_tot = tot_tsl - tot_bh
    d_gt_tot  = tot_gt  - tot_bh
    d_mc_tot  = tot_mc  - tot_bh
    print(f"{'TOTAL':6}  {_fmt(tot_bh):>12}  {_fmt(tot_tsl):>12}  {_fmtp(_pp(tot_bh, tot_tsl)):>10}  "
          f"{_fmt(tot_gt):>12}  {_fmtp(_pp(tot_bh, tot_gt)):>10}  "
          f"{_fmt(tot_mc):>12}  {_fmtp(_pp(tot_bh, tot_mc)):>10}\n")