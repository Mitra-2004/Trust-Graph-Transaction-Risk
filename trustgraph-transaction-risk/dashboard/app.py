import streamlit as st
import pandas as pd
import networkx as nx

st.set_page_config(page_title="TrustGraph", layout="wide")
st.title("TrustGraph — Payment Relationship Intelligence")

df = pd.read_csv("data/transactions.csv")
st.metric("Transactions", f"{len(df):,}")
st.metric("Unique Customers", df.customer.nunique())
st.metric("Unique Merchants", df.merchant.nunique())

merchant_counts = df.groupby("merchant").size().sort_values(ascending=False).head(15)
st.subheader("Most Connected Merchants")
st.bar_chart(merchant_counts)

st.subheader("Potentially Interesting Devices")
device = df.groupby("device").agg(
    customers=("customer","nunique"),
    merchants=("merchant","nunique"),
    transactions=("device","size")
).sort_values(["customers","merchants"], ascending=False).head(25)
st.dataframe(device, use_container_width=True)

st.caption("Graph construction is performed by src/generate_graph.py. The dashboard uses synthetic relationships.")
