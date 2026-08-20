
from .stock_pool import get_mainboard_pool
from .stock_scanner import scan_market_stocks, find_strong_cases


def get_stock_market():

    stocks = get_mainboard_pool()

    quotes = scan_market_stocks(stocks)

    up = len([x for x in quotes if x["change"] > 0])
    down = len([x for x in quotes if x["change"] < 0])

    return {
        "stocks": quotes,
        "up": up,
        "down": down,
        "strong": find_strong_cases(quotes)
    }
