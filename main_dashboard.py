
import streamlit as st
import pandas as pd

from market_sense.data_provider import get_stock_market


st.set_page_config(
    page_title="MarketSense StockScan",
    layout="wide"
)

st.title("📊 MarketSense 股票扫描版")


tabs = st.tabs([
    "🌤 市场雷达",
    "🔥 强势案例",
    "💼 持仓监控",
    "📒 交易日志",
    "🧠 交易画像",
    "📝 复盘助手"
])


if "market" not in st.session_state:
    st.session_state.market = None


with tabs[0]:

    if st.button("🔄 扫描市场"):

        st.session_state.market = get_stock_market()

    if st.session_state.market:

        m = st.session_state.market

        c1,c2 = st.columns(2)

        c1.metric("上涨数量", m["up"])
        c2.metric("下跌数量", m["down"])

        st.dataframe(
            pd.DataFrame(m["stocks"]),
            use_container_width=True
        )

with tabs[1]:

    if st.session_state.market:

        st.dataframe(
            pd.DataFrame(
                st.session_state.market["strong"]
            ),
            use_container_width=True
        )
    else:
        st.info("请先扫描市场")

with tabs[2]:
    st.info("持仓监控")

with tabs[3]:
    st.info("交易日志")

with tabs[4]:
    st.info("交易画像")

with tabs[5]:
    st.info("复盘助手")
