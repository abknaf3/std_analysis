import pandas as pd
import streamlit as st

st.title("Student Performance Analysis")

df = pd.read_csv("student.CSV")

st.subheader("Dataset preview")
st.dataframe(df.head())

st.subheader("Dataset Summary")
st.write(df.describe())

if st.button("Show Dataset"):
	st.dataframe(df)

min_age = st.slider("Select Minimum age", 0, 45, 0)
filtered_df = df[df["age"] >= min_age]
st.dataframe(filtered_df)

uploaded_file = st.file_uploader("Upload CSV file")

if uploadd_file:
    df = pd.raed_csv(Uploaded_file)
    st.dataframe(df)