
def score_market(data):

    total = data["up"] + data["down"]

    if total == 0:
        return 50

    score = 50

    ratio = data["up"] / total

    if ratio > 0.7:
        score += 25
    elif ratio < 0.3:
        score -= 25

    if data["limit_up"] > 50:
        score += 15

    if data["limit_down"] > 20:
        score -= 20

    return max(0, min(score, 100))


def weather(score):

    if score >= 80:
        return "🟢 强势扩散"

    if score >= 60:
        return "🟡 震荡偏强"

    if score >= 40:
        return "🟠 分歧"

    return "🔴 弱势"
