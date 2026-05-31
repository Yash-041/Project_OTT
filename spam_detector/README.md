# 📧 Spam Email Detector

A Python-based Machine Learning project that trains a Naive Bayes
classifier to detect spam emails — exactly like Gmail's spam filter.
Built using Scikit-learn, Pandas, and Matplotlib.

---

## 📌 What This Project Does

- Reads a labelled email dataset (spam and ham)
- Cleans and preprocesses the text data
- Converts text into numbers using TF-IDF Vectorisation
- Trains a Naive Bayes classifier on the email data
- Evaluates model accuracy, precision, and recall
- Saves a confusion matrix chart to the outputs folder
- Predicts whether any new email is spam or not spam

---

## 🛠️ Libraries Used

| Library      | Purpose                                  |
|--------------|------------------------------------------|
| Pandas       | Load and explore the email dataset       |
| NumPy        | Numerical operations                     |
| Scikit-learn | TF-IDF, model training, evaluation       |
| Matplotlib   | Confusion matrix chart                   |
| os           | Create output folders                    |

---

## 📁 Project Structure

spam_detector/
├── data/
│   └── emails.csv            ← Email dataset file
├── outputs/
│   └── charts/
│       └── confusion_matrix.png ← Model evaluation chart
├── main.py                   ← Run this file
└── README.md                 ← You are reading this

---

## 📊 Input File Format

Your emails.csv file must have these two columns:

Label,Message
ham,Hey are we still meeting at 5 today
spam,WIN a FREE iPhone Click now to claim your prize
ham,Please submit your assignment before Friday
spam,Congratulations you have won 1 crore rupees

Label values:
- ham  → Normal legitimate email
- spam → Unwanted spam email

---

## ▶️ How to Run

Step 1 — Install required libraries
    pip install pandas numpy scikit-learn matplotlib

Step 2 — Place your emails.csv file inside the data/ folder

Step 3 — Run the project
    python main.py

Step 4 — Check the outputs/charts/ folder for the confusion matrix

---

## 📤 Output

After running main.py you will get:

1. Accuracy score printed in the terminal
   → Example: Accuracy: 97.85%

2. Classification report printed in the terminal
   → Precision, Recall, and F1-score for Ham and Spam

3. outputs/charts/confusion_matrix.png
   → Visual chart showing correct and incorrect predictions

4. Live email predictions printed in the terminal
   → Tests 4 sample emails and shows SPAM or NOT SPAM

---

## 📋 Sample Terminal Output

Accuracy: 97.85%

Classification Report:
              precision    recall  f1-score
Ham              0.98       0.99      0.99
Spam             0.97       0.92      0.94

Live Email Test:
----------------------------------------
🚨 SPAM     → Win a free iPhone click now
✅ NOT SPAM → Hey are we meeting at 5
🚨 SPAM     → Urgent your account is at risk
✅ NOT SPAM → Please send me the notes

---

## 🧠 How It Works

Step 1 — Load
    Read emails.csv using Pandas

Step 2 — Clean
    Convert text to lowercase
    Remove punctuation and special characters

Step 3 — Vectorise
    Convert text to numbers using TF-IDF Vectoriser
    Top 3000 most important words are used as features

Step 4 — Train
    Split data — 80% training, 20% testing
    Train Naive Bayes classifier on training data

Step 5 — Evaluate
    Test model on unseen data
    Measure accuracy, precision, recall

Step 6 — Predict
    Pass any new email through the trained model
    Model returns SPAM or NOT SPAM instantly

---

## 💡 Ideas to Extend This Project

- Try Logistic Regression and compare accuracy
- Plot a bar chart of the top 20 most common spam words
- Add input() so users can type any email to check
- Save the trained model using pickle for reuse
- Try on an SMS spam dataset

---

## 🎯 Skills Demonstrated

- Text data loading and preprocessing with Pandas
- TF-IDF feature extraction with Scikit-learn
- Train/test split and model training
- Naive Bayes classification
- Model evaluation — accuracy, precision, recall
- Confusion matrix visualisation with Matplotlib
- End-to-end ML pipeline from raw data to prediction

---

## 🌍 Real-World Connection

This project replicates the core logic behind:
- Gmail spam filter
- SMS spam detection
- YouTube comment moderation
- Twitter/X bot detection

---

## 👨‍💻 Author

Built as part of the Python + AI/ML Book
Chapter 16 — Capstone Projects