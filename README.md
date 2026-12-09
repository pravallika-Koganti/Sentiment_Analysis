# Sentiment Analysis

## Project Overview
This project is a Machine Learning-based Sentiment Analysis application that classifies text into three categories: Positive, Negative, and Neutral.

It uses the Twitter US Airline Sentiment dataset to train a Logistic Regression model.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorization
- Logistic Regression
- Streamlit
- Joblib

## Features
- Accepts user text as input.
- Cleans the input text.
- Converts text into numerical features using TF-IDF.
- Predicts Positive, Negative, or Neutral sentiment.
- Displays the prediction result through a Streamlit web application.

## Dataset
- Dataset: Twitter US Airline Sentiment
- Total records: 14,640
- Training data: 11,712
- Testing data: 2,928

## Model Performance
- Algorithm: Logistic Regression
- Feature Extraction: TF-IDF
- Accuracy: 80.53%

## Project Files
- App.py – Streamlit application.
- sentiment_model_final.pkl – Trained machine learning model.
- tfidf_vectorizer_final.pkl – Saved TF-IDF vectorizer.

## Installation and Setup

1. Clone the repository:

   git clone https://github.com/pravallika-Koganti/Sentiment-Analysis.git

2. Navigate to the project folder:

   cd Sentiment-Analysis

3. Install required libraries:

   pip install streamlit pandas numpy scikit-learn joblib

4. Run the application:

   streamlit run app.py

## Output
The application displays one of the following sentiment predictions:
- Positive Sentiment
- Negative Sentiment
- Neutral Sentiment

## Author
Koganti Naga Pravallika