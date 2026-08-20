
from datetime import datetime


def calculate_score(up, down, limit_up, limit_down):

    total = up + down

    if total == 0:
        return 50

    score = 50

    ratio = up / total

    if ratio > 0.7:
        score += 25
    elif ratio < 0.3:
        score -= 25

    if limit_up > 50:
        score += 15

    if limit_down > 20:
        score -= 20

    return max(0, min(score, 100))


def weather(score):

    if score >= 80:
        return "🟢 晴朗"
    elif score >= 60:
        return "🟡 多云"
    elif score >= 40:
        return "🟠 阴天"

    return "🔴 暴雨"


def update_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
