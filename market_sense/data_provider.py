
"""
MarketSense V4.3 数据层

目前：
- 保留云端兼容接口

下一步：
- 替换为腾讯行情真实接口
"""

from datetime import datetime


def get_fast_market():

    # 临时数据结构
    # 后续替换为真实行情请求

    return {
        "update_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "up": 2100,
        "down": 1050,
        "limit_up": 45,
        "limit_down": 8,
        "amount": 8500,
        "amount_change": 12
    }


def get_market_summary(data):

    return {
        "上涨家数": data["up"],
        "下跌家数": data["down"],
        "涨停": data["limit_up"],
        "跌停": data["limit_down"],
        "成交额": data["amount"],
        "成交变化": data["amount_change"]
    }
