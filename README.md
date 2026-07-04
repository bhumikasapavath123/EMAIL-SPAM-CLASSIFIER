# 📧 Email Spam Classifier

## 📌 Project Overview

The **Email Spam Classifier** is a Machine Learning application that automatically classifies email or SMS messages as **Spam** or **Not Spam (Ham)**. The project uses **Natural Language Processing (NLP)** techniques to preprocess text and a **Multinomial Naive Bayes** algorithm for accurate spam detection.

This project demonstrates the practical application of machine learning in email filtering and is suitable for students, beginners, internships, and portfolio projects.

---

## 🚀 Features

* Detects whether a message is **Spam** or **Not Spam**
* Uses **TF-IDF Vectorization** for text feature extraction
* Implements the **Multinomial Naive Bayes** classification algorithm
* Interactive web interface built with **Streamlit**
* Easy to train with new datasets
* Fast and lightweight prediction model

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Natural Language Processing (NLP)
* TF-IDF Vectorizer
* Multinomial Naive Bayes
* Streamlit

---

## 📂 Project Structure

```
Email-Spam-Classifier/
│
├── data/
│   └── spam.csv
│
├── models/
│   └── spam_classifier.pkl
│
├── app.py
├── train.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Dataset

This project uses the **SMS Spam Collection Dataset**, which contains labeled messages categorized as:

* **Ham (0)** – Legitimate message
* **Spam (1)** – Unwanted or promotional message

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/Email-Spam-Classifier.git
```

### 2. Navigate to the Project Folder

```bash
cd Email-Spam-Classifier
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Train the Model

```bash
python train.py
```

### Launch the Streamlit Application

```bash
streamlit run app.py
```

---

## 🧠 Machine Learning Workflow

1. Load the dataset
2. Clean and preprocess the text
3. Convert text into numerical features using TF-IDF
4. Split the dataset into training and testing sets
5. Train the Multinomial Naive Bayes model
6. Evaluate model performance
7. Save the trained model
8. Predict whether new messages are Spam or Not Spam

---

## 📈 Expected Accuracy

The model typically achieves an accuracy of **95%–99%**, depending on the dataset and preprocessing techniques.

---

## 🎯 Future Enhancements

* Support for multiple languages
* Deep Learning models (LSTM, GRU, BERT)
* Email attachment analysis
* Real-time email filtering
* Cloud deployment
* Improved text preprocessing and feature engineering

---

## 💡 Learning Outcomes

By completing this project, you will learn:

* Text preprocessing with NLP
* Feature extraction using TF-IDF
* Machine Learning model training
* Model evaluation
* Building web applications with Streamlit
* Saving and loading trained models

---

## 🤝 Contributing

Contributions are welcome. Feel free to fork the repository, create a feature branch, and submit a pull request with improvements or bug fixes.

---

## 📄 License

This project is licensed under the MIT License. You are free to use, modify, and distribute it for educational and personal purposes.

---

## 👨‍💻 Author

**sapavath bhumika**

If you found this project useful, consider giving it a ⭐ on GitHub.
