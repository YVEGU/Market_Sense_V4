
"""
Cloud data provider.

Later replace the mock data with Tencent quote API.
"""


def get_fast_market():

    return {
        "up": 2100,
        "down": 1050,
        "limit_up": 45,
        "limit_down": 8,
        "amount_change": 12
    }


def get_deep_scan():

    return [
        {
            "code": "000001",
            "name": "示例股票",
            "change": "+7.5%",
            "reason": "突破"
        }
    ]
