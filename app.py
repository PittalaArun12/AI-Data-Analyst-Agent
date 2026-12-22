import pandas as pd
import streamlit as st
from dotenv import load_dotenv

from agent import answer

load_dotenv()

st.title("AI Data Analyst")
st.caption("Upload a CSV and ask questions in plain English.")

file = st.file_uploader("CSV file", type="csv")
df = pd.read_csv(file if file else "data/sales.csv")
if not file:
    st.info("Using the sample sales data.")

st.dataframe(df.head())
left, right = st.columns(2)
left.metric("Rows", len(df))
right.metric("Missing values", int(df.isna().sum().sum()))

question = st.text_input("Your question",
                         placeholder="Which city had the highest sales?")

if st.button("Analyse") and question:
    try:
        with st.spinner("Working on it..."):
            out = answer(question, df)
    except Exception as err:  # missing key, network, rate limit
        st.error(f"Could not reach the model: {err}")
        st.stop()

    if out["ok"]:
        st.subheader("Answer")
        st.write(out["result"])
        if out["fig"]:
            st.pyplot(out["fig"])
    else:
        st.error(f"Failed after {out['tries']} tries: {out['error']}")

    with st.expander(f"Code used (attempts: {out['tries']})"):
        st.code(out["code"], language="python")
