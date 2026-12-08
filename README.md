# 🤖 AI FAQ Chatbot Using Natural Language Processing

## 📌 Project Overview

The AI FAQ Chatbot is a Python-based interactive application developed using Natural Language Processing (NLP) techniques. It is designed to answer frequently asked questions by understanding the user's input and identifying the most relevant question from a predefined knowledge base.

The application uses TF-IDF (Term Frequency-Inverse Document Frequency) vectorization and Cosine Similarity to compare user queries with stored FAQ questions and return the most suitable answer.

This project demonstrates how NLP and machine learning techniques can be used to develop a simple question-answering system.

## 🎯 Project Objectives

- Develop an interactive FAQ chatbot using Python.
- Understand and implement basic NLP techniques.
- Convert text questions into numerical representations.
- Identify similar questions using Cosine Similarity.
- Provide relevant responses through a user-friendly interface.
- Maintain conversation history during the session.

## ✨ Key Features

- Interactive chatbot interface built with Streamlit.
- Predefined FAQ knowledge base.
- Natural Language Processing-based question matching.
- TF-IDF text vectorization.
- Cosine Similarity-based matching.
- Real-time responses to user questions.
- Similarity score for matched questions.
- Chat history management.
- Clear Chat functionality.
- Sample questions displayed in the sidebar.
- User-friendly and responsive interface.

## 🛠️ Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Scikit-learn | Machine learning and text processing |
| TF-IDF | Text vectorization |
| Cosine Similarity | Question similarity measurement |
| NLP | Natural language processing |

## 🧠 Working Methodology

The chatbot follows a text-matching approach to identify the most relevant answer.

### Step 1: FAQ Knowledge Base
A predefined collection of frequently asked questions and their corresponding answers is created.

### Step 2: Text Preprocessing and Vectorization
The TF-IDF vectorizer converts FAQ questions into numerical vectors based on the importance of words.

### Step 3: User Input
The user enters a question through the Streamlit chat interface.

### Step 4: Similarity Calculation
Cosine Similarity compares the user's question vector with the stored FAQ question vectors.

### Step 5: Best Match Identification
The chatbot identifies the question with the highest similarity score.

### Step 6: Response Generation
If the similarity score meets the defined threshold, the corresponding answer is displayed. Otherwise, the chatbot provides a fallback response asking the user to try another question.

## 📂 Project Structure

```text
CodeAlpha_FAQ_Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
│
└── screenshots/
    ├── homepage.png
    ├── sample_question.png
    ├── chatbot_response.png
    └── sidebar.png
