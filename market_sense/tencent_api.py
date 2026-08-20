
import requests


def fetch_quotes(codes):
    url = "https://qt.gtimg.cn/q=" + ",".join(codes)
    r = requests.get(url, timeout=15)
    r.encoding = "gbk"
    return r.text


def parse_quotes(text):
    result = []

    for item in text.split(";"):
        if "~" not in item:
            continue

        try:
            x = item.split("~")

            result.append({
                "code": x[2],
                "name": x[1],
                "price": float(x[3]),
                "change": float(x[32])
            })

        except:
            continue

    return result
