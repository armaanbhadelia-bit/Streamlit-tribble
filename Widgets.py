import streamlit as st
import numpy as np
import pandas as pd

st.write("This is a simple Text Input")

name = st.text_input("Enter your name:", "Type here...")
if name not in ["", "Type here..."]:
    st.write(f"Hello, {name}!")

age = st.slider("Select your age:", 0, 100, 25)
st.write(f"You are {age} years old.")


options = st.multiselect(
    "Select your favorite fruits:", 
    ["Apple", "Banana", "Cherry", "Date", "Elderberry"],    
    default=["Apple", "Banana"]
)
st.write("You selected:", [f"{option}" for option in options])

options1 = ["Option 1", "Option 2", "Option 3", "Option 4"]
choice = st.radio("Select an option:", options1)
st.write(f"You selected: {choice}")

choice1 = st.selectbox("Select an option from the dropdown:", options1)
st.write(f"You selected: {choice1}")    

Uploaded_file = st.file_uploader("Upload a file:")
if Uploaded_file is not None:
    st.write("File uploaded successfully!")
    st.write("File name:", Uploaded_file.name)
    st.write("File type:", Uploaded_file.type)
    st.write("File size:", Uploaded_file.size, "bytes")
    