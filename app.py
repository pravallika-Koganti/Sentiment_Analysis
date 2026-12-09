import streamlit as st
import joblib
import re

# Load the saved model and vectorizer
model = joblib.load("sentiment_model_final.pkl")
tfidf = joblib.load("tfidf_vectorizer_final.pkl")

# Text cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r'@\w+', '', text)
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

# Application title
st.title("Sentiment Analysis")

st.write("Enter a tweet or sentence to predict its sentiment.")

# User input
user_text = st.text_area("Enter your text here:")

# Prediction button
if st.button("Predict Sentiment"):

    if user_text.strip():

        cleaned_text = clean_text(user_text)

        if not cleaned_text:
            st.warning("Please enter meaningful text.")
        else:
            vectorized_text = tfidf.transform([cleaned_text])

            prediction = model.predict(vectorized_text)[0]

            st.subheader("Prediction Result")

            if prediction == "positive":
                st.success("Positive Sentiment")

            elif prediction == "negative":
                st.error("Negative Sentiment")

            else:
                st.info("Neutral Sentiment")

    else:
        st.warning("Please enter some text.")