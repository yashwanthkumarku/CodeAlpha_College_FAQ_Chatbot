# 🎓 College FAQ Chatbot

An AI-powered College FAQ Chatbot built using Python, Streamlit, NLP, and Machine Learning techniques. It helps students get answers to frequently asked college-related questions.

## 📌 Project Overview

The College FAQ Chatbot is designed to answer questions about college courses, admissions, scholarships, hostel facilities, and other information.

It uses Natural Language Processing (NLP) techniques to identify the most relevant FAQ based on the user's question.

**College:** Greenfield College of Science and Technology (GCST) — fictional sample college.

## ✨ Features

- Interactive chatbot interface using Streamlit
- Answers frequently asked college questions
- Text preprocessing and cleaning
- TF-IDF vectorization
- Cosine similarity for FAQ matching
- Similarity threshold for rejecting unrelated questions
- Suggested questions
- Chat history and clear conversation option
- Matching score display

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- Natural Language Processing (NLP)
- TF-IDF Vectorizer
- Cosine Similarity

## 📂 Project Structure

```text
CodeAlpha_College_FAQ_Chatbot/
│
├── data/
│   └── faqs.csv
│
├── src/
│   ├── chatbot.py
│   └── preprocessing.py
│
├── app.py
├── test_chatbot.py
├── test_questions.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd CodeAlpha_College_FAQ_Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

## 🧠 How It Works

1. The chatbot loads FAQ questions and answers from a CSV file.
2. User input is cleaned using text preprocessing.
3. TF-IDF converts FAQ questions into numerical vectors.
4. Cosine similarity compares the user's question with stored FAQ questions.
5. The chatbot selects the most similar FAQ.
6. If the similarity score is below the configured threshold, it returns a fallback response.

## 🧪 Testing

The project includes test scripts:

```bash
python test_chatbot.py
python test_questions.py
```

## 🎯 Learning Outcomes

- Understanding NLP preprocessing
- Working with TF-IDF vectorization
- Understanding cosine similarity
- Building a basic FAQ chatbot
- Developing an interactive Streamlit application
- Testing and organizing a Python project

## 👨‍💻 Internship Project

Developed as part of the **CodeAlpha Artificial Intelligence Internship**.

**Project:** College FAQ Chatbot

---

*Note: Greenfield College of Science and Technology is a fictional sample college used for this demonstration project.*