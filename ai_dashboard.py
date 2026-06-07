import streamlit as st
import pandas as pd
import plotly.express as px

# Title
st.title("📊 AI Sales Dashboard")

# Load Data
df = pd.read_csv("Advertising.csv")

# Show Dataset
st.subheader("Dataset Preview")
st.write(df.head())

# Data Cleaning
df.dropna(inplace=True)

# KPIs
st.subheader("📌 Key Metrics")
total_sales = df["Sales"].sum()
avg_sales = df["Sales"].mean()

st.write(f"💰 Total Sales: {total_sales}")
st.write(f"📈 Average Sales: {avg_sales:.2f}")

# Filter
st.subheader("🔍 Filter Data")
channel = st.selectbox("Select Advertising Channel", ["TV", "Radio", "Newspaper"])

# Visualization 1 - Scatter
st.subheader("📊 Sales vs Selected Channel")
fig1 = px.scatter(df, x=channel, y="Sales", title=f"{channel} vs Sales")
st.plotly_chart(fig1)

# Visualization 2 - Bar Chart
st.subheader("📊 Average Spending")
avg_values = df[["TV", "Radio", "Newspaper"]].mean()
fig2 = px.bar(x=avg_values.index, y=avg_values.values, title="Average Ad Spending")
st.plotly_chart(fig2)

# Visualization 3 - Pie Chart
st.subheader("📊 Contribution Share")
fig3 = px.pie(values=avg_values.values, names=avg_values.index, title="Ad Share")
st.plotly_chart(fig3)

# Visualization 4 - Line Chart
st.subheader("📊 Sales Trend")
fig4 = px.line(df, y="Sales", title="Sales Over Time")
st.plotly_chart(fig4)

# Visualization 5 - Correlation Heatmap
st.subheader("📊 Correlation Heatmap")
corr = df.corr()
fig5 = px.imshow(corr, text_auto=True, title="Correlation Matrix")
st.plotly_chart(fig5)