
from .tencent_api import fetch_quotes, parse_quotes


def scan_market_stocks(codes):

    batch_size = 50
    all_quotes = []

    for i in range(0, len(codes), batch_size):

        batch = codes[i:i+batch_size]

        text = fetch_quotes(batch)

        all_quotes.extend(
            parse_quotes(text)
        )

    return all_quotes


def find_strong_cases(quotes):

    result = []

    for q in quotes:

        if q["change"] >= 5:
            q["reason"] = "强势上涨"
            result.append(q)

    return sorted(
        result,
        key=lambda x:x["change"],
        reverse=True
    )
