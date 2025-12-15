import streamlit as st
import pandas as pd

file = st.file_uploader("Upload your file:",type=["csv","xlsx"])
if file:
    name = file.name
    st.write("File name:",name)
    if name.endswith("csv"):
        df =pd.read_csv(file)
    elif name.endswith("xlsx"):
        df =pd.read_excel(file)
    visual = st.selectbox("Select a visualisation type:",["Dataframe","Linechart","Barchart","Areachart","Scatterchart",])
    
    st.subheader("Preview:")

    if visual == "Dataframe":
        preview= st.dataframe(df.head())
    elif visual == "Linechart":
        preview= st.line_chart(df.head())
    elif visual == "Barchart":
        preview= st.bar_chart(df.head())
    elif visual == "Areachart":
        preview= st.area_chart(df.head())
    elif visual == "Scatterchart":
        preview= st.scatter_chart(df.head())
st.write("")
st.write("")
st.page_link(page="dashboard.py",label="Dashboard")