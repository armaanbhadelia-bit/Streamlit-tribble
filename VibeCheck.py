import streamlit as st
from textblob import TextBlob 

st.write("This is a simple Vibe Check App 😜")

# Using st.text_area is slightly better than text_input for longer articles!
article = st.text_area("Enter The Article", "Type here...")

# The Action Trigger
if st.button("Analyze Vibe"):
    if article and article != "Type here...":
        st.write("Analyzing the article...")
        
        # The NLP Brains
        blob = TextBlob(article)
        sentiment_score = blob.sentiment.polarity
        
        # The Visual Output
        if sentiment_score > 0.1:
            st.success(f"Positive 🟢 (Score: {sentiment_score:.2f})")
            st.balloons() # The Polish!
        elif sentiment_score < -0.1:
            st.error(f"Negative 🔴 (Score: {sentiment_score:.2f})")
        else:
            st.info(f"Neutral ⚪ (Score: {sentiment_score:.2f})")
    else:
        st.warning("Please enter some text to analyze!")