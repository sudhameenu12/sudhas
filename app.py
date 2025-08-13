import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Auto Data Viz", layout="wide")

st.title("📊 Automated Data Visualization Tool")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success("File uploaded successfully!")

    st.subheader("Preview")
    st.dataframe(df.head())

    numeric_cols = df.select_dtypes(include='number').columns.tolist()
    categorical_cols = df.select_dtypes(exclude='number').columns.tolist()

    chart_type = st.selectbox("Choose chart type", ["Bar", "Line", "Pie", "Scatter"])

    if chart_type == "Bar":
        x = st.selectbox("X-axis (categorical)", categorical_cols)
        y = st.selectbox("Y-axis (numeric)", numeric_cols)
        fig = px.bar(df, x=x, y=y, color=x)
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Line":
        x = st.selectbox("X-axis", df.columns)
        y = st.selectbox("Y-axis", numeric_cols)
        fig = px.line(df, x=x, y=y)
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Pie":
        names = st.selectbox("Labels", categorical_cols)
        values = st.selectbox("Values", numeric_cols)
        fig = px.pie(df, names=names, values=values)
        st.plotly_chart(fig, use_container_width=True)

    elif chart_type == "Scatter":
        x = st.selectbox("X-axis", numeric_cols)
        y = st.selectbox("Y-axis", numeric_cols)
        color = st.selectbox("Color by", categorical_cols)
        fig = px.scatter(df, x=x, y=y, color=color)
        st.plotly_chart(fig, use_container_width=True)
