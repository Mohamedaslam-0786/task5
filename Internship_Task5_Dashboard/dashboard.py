import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Interactive Sales Dashboard")

data = {
    "Month":["Jan","Feb","Mar","Apr","May","Jun"],
    "Sales":[12000,15000,18000,17000,22000,26000],
    "Category":["Electronics","Clothing","Furniture","Electronics","Clothing","Furniture"],
    "Profit":[3000,4000,5000,4500,6000,7000]
}

df = pd.DataFrame(data)

st.sidebar.header("Filters")
category = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[df["Category"].isin(category)]

col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"₹{filtered_df['Sales'].sum():,}")
col2.metric("Total Profit", f"₹{filtered_df['Profit'].sum():,}")
col3.metric("Average Sales", f"₹{filtered_df['Sales'].mean():,.0f}")

fig1 = px.line(filtered_df, x="Month", y="Sales", markers=True, title="Sales Trend")
st.plotly_chart(fig1, use_container_width=True)

cat_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()
fig2 = px.bar(cat_sales, x="Category", y="Sales", title="Category-wise Sales")
st.plotly_chart(fig2, use_container_width=True)

profit_data = filtered_df.groupby("Category")["Profit"].sum().reset_index()
fig3 = px.pie(profit_data, names="Category", values="Profit", title="Profit Distribution")
st.plotly_chart(fig3, use_container_width=True)

st.subheader("Actionable Insights")
st.write("• Electronics generates the highest sales.")
st.write("• Sales show an upward trend.")
st.write("• Focus on profitable categories.")
