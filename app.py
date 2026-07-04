import streamlit as st
import pickle

# Load model
model = pickle.load(open("models/spam_classifier.pkl", "rb"))

st.title("?? Email Spam Classifier")

message = st.text_area("Enter Email Message")

if st.button("Predict"):
    prediction = model.predict([message])[0]

    if prediction == 1:
        st.error("?? Spam Email")
    else:
        st.success("? Not Spam")