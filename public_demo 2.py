
import streamlit as st
import pandas as pd

st.set_page_config(page_title="GlobalStock AI V8", layout="wide")
st.title("GlobalStock AI V8")
st.warning("Public demo · Synthetic data, not live NSE prices")

sample = pd.DataFrame({
    "Stock": ["RELIANCE", "TCS", "INFY"],
    "Sample price (₹)": [1200.0, 3500.0, 1500.0],
    "Sample volume": [100000, 80000, 120000],
    "Prediction": ["Model not connected"] * 3
})

if "entered" not in st.session_state:
    st.session_state.entered = False

if not st.session_state.entered:
    st.header("Welcome")
    stocks = st.multiselect(
        "Choose your watchlist",
        sample["Stock"].tolist(),
        default=sample["Stock"].tolist()
    )
    if st.button("Open dashboard", type="primary"):
        if stocks:
            st.session_state.stocks = stocks
            st.session_state.entered = True
            st.rerun()
        else:
            st.warning("Select at least one stock.")
else:
    st.header("Market dashboard")
    st.dataframe(
        sample[sample["Stock"].isin(st.session_state.stocks)],
        hide_index=True,
        use_container_width=True
    )
    st.info("Charts and volume signals need a licensed data feed.")
    st.caption("No broker connection or trading access.")
    if st.button("Back to welcome"):
        st.session_state.entered = False
        st.rerun()
