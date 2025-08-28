import streamlit as st
import joblib
import os

# Load the vectorizer and model
vectorizer = joblib.load('models/tfidf.pkl')
model = joblib.load('models/sentiment_model_Logistic_Regression.pkl')

# App title and description
st.title("Sentiment Analysis Web App")
st.write("Enter a customer review below to predict its sentiment.")

# Input box
review = st.text_area("Customer Review", height=150)

# Predict button
if st.button("Predict"):
    if review.strip() == "":
        st.warning("Please enter a review.")
    else:
        vector = vectorizer.transform([review])
        prediction = model.predict(vector)[0]
        st.success(f"Predicted Sentiment: **{prediction}**")
