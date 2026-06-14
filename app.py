import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI BI Agent", layout="wide")

df = pd.read_csv("dataset/Sample - Superstore.csv", encoding="latin1")

st.title("📊 AI Powered BI Chat Agent")

query = st.text_input("Ask a business question:")

def bi_agent(q):
    q = q.lower()

    if "total sales" in q:
        return f"Total Sales = {df['Sales'].sum():,.2f}"

    if "total profit" in q:
        return f"Total Profit = {df['Profit'].sum():,.2f}"

    if "best category" in q:
        return df.groupby('Category')['Sales'].sum().idxmax()

    if "top customer" in q:
        return df.groupby('Customer Name')['Sales'].sum().idxmax()

    if "best region" in q:
        return df.groupby('Region')['Profit'].sum().idxmax()

    return "Question not supported yet"

if query:
    st.subheader("Answer")
    st.write(bi_agent(query))