
import streamlit as st
import pandas as pd

from market_sense.data_provider import (
    get_fast_market,
    get_market_summary
)

from market_sense.market_engine import (
    score_market,
    weather
)


st.set_page_config(
    page_title="MarketSense Cloud V4.3",
    layout="wide"
)

st.title("📊 MarketSense Cloud V4.3")


tabs = st.tabs([
    "🌤 市场雷达",
    "🔥 强势案例",
    "💼 持仓监控",
    "📒 交易日志",
    "🧠 交易画像",
    "📝 复盘助手"
])


with tabs[0]:

    st.subheader("快速市场摘要")

    if st.button("🔄 刷新行情"):

        st.session_state.market = get_fast_market()


    market = st.session_state.get(
        "market",
        get_fast_market()
    )

    score = score_market(market)

    c1,c2,c3,c4 = st.columns(4)

    c1.metric("市场评分", score)
    c2.metric("市场状态", weather(score))
    c3.metric("涨停", market["limit_up"])
    c4.metric("跌停", market["limit_down"])


    st.dataframe(
        pd.DataFrame(
            [get_market_summary(market)]
        ),
        use_container_width=True
    )


with tabs[1]:
    st.info("下一步接入3193只主板深度扫描")


with tabs[2]:
    st.info("下一步接入持仓强弱比较")


with tabs[3]:
    st.info("交易记录")


with tabs[4]:
    st.info("交易画像")


with tabs[5]:
    st.info("每日复盘")
