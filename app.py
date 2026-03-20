import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Water Quality Monitoring Dashboard")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    data = pd.read_csv(uploaded_file)
    st.write("Data Preview")
    st.write(data)

    st.subheader("pH Graph")
    if "pH" in data.columns:
        st.line_chart(data["pH"])

    st.subheader("Turbidity Graph")
    if "Turbidity" in data.columns:
        st.line_chart(data["Turbidity"])

    st.subheader("Ammonia Graph")
    if "Ammonia" in data.columns:
        st.line_chart(data["Ammonia"])
