import streamlit as st
import numpy as np
import pandas as pd


st.title("My First Streamlit App")

st.write("This is a simple Streamlit app that demonstrates basic functionality.")

df = pd.DataFrame({
    'Column 1': np.random.randn(10),
    'Column 2': np.random.randn(10)
})

st.write("Here is a random DataFrame:")
st.dataframe(df)

chart_data = pd.DataFrame(
    np.random.randn(20, 3), columns=['a', 'b', 'c'])
st.line_chart(chart_data)
