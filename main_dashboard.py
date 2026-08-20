
import streamlit as st
import pandas as pd

from market_sense.data_provider import (
    get_fast_market,
    get_deep_scan
)

from market_sense.market_engine import (
    calculate_score,
    weather,
    update_time
)


st.set_page_config(
    page_title="MarketSense Cloud",
    layout="wide"
)


st.title("📊 MarketSense Cloud V4.2.1")


tabs = st.tabs([
    "🌤 市场雷达",
    "🔥 深度扫描",
    "💼 持仓监控",
    "📒 交易日志",
    "🧠 交易画像",
    "📝 复盘助手"
])


with tabs[0]:

    st.subheader("快速市场扫描")

    if st.button("🔄 刷新市场"):

        st.session_state.market = get_fast_market()


    market = st.session_state.get(
        "market",
        get_fast_market()
    )


    score = calculate_score(
        market["up"],
        market["down"],
        market["limit_up"],
        market["limit_down"]
    )


    c1, c2, c3, c4 = st.columns(4)

    c1.metric("情绪评分", score)
    c2.metric("市场天气", weather(score))
    c3.metric("涨停", market["limit_up"])
    c4.metric("跌停", market["limit_down"])

    st.info(
        f"更新时间: {update_time()}"
    )


with tabs[1]:

    st.subheader("🔥 深度扫描")

    if st.button("开始扫描"):

        st.dataframe(
            pd.DataFrame(get_deep_scan()),
            use_container_width=True
        )


with tabs[2]:
    st.info("持仓监控模块")


with tabs[3]:
    st.info("交易日志模块")


with tabs[4]:
    st.info("交易画像模块")


with tabs[5]:
    st.info("复盘助手模块")
