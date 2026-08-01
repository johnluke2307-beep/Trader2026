"""Institutional mean-reversion research platform.

The purpose of this package is to determine whether a genuine statistical edge
exists in intraday mean reversion on CME equity index futures *after realistic
costs*, and to reject the strategy when it does not.

Live order execution is not implemented anywhere in this package. There is no
order router, no broker credential handling, and no code path that can transmit
an order to a venue.
"""

__version__ = "0.1.0"

LIVE_TRADING_ENABLED = False
"""Hard guard. No module in this package may place a live order.

This constant exists so that any future execution adapter has an explicit,
greppable gate to check. It is never set to True by library code.
"""
