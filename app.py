
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ---------------- CUSTOM DESIGN ----------------

st.title("🤖 AI FAQ Chatbot")

st.markdown(
    "Welcome! Ask me anything about Python, programming, "
    "technology, education, and careers."
)

st.divider()

# ---------------- FAQ KNOWLEDGE BASE ----------------

faq_data = {
    "What is Python?":
        "Python is a high-level, interpreted programming language "
        "known for its simple syntax and readability.",

    "What is Artificial Intelligence?":
        "Artificial Intelligence (AI) is a branch of computer science "
        "that enables machines to perform tasks that normally require human intelligence.",

    "What is Machine Learning?":
        "Machine Learning is a subset of AI that allows computers "
        "to learn patterns from data and make predictions.",

    "What is Streamlit?":
        "Streamlit is an open-source Python framework used to create "
        "interactive web applications quickly.",

    "What is Data Science?":
        "Data Science is the field of extracting useful insights "
        "from structured and unstructured data using statistics, "
        "programming, and machine learning.",

    "What is an internship?":
        "An internship is a short-term work experience that helps "
        "students gain practical knowledge and professional skills.",

    "What is GitHub?":
        "GitHub is a platform used to store, manage, and collaborate "
        "on software development projects using Git.",

    "What is NLP?":
        "Natural Language Processing (NLP) is a branch of AI that "
        "helps computers understand and process human language.",

    "What is Python used for?":
        "Python is used in web development, automation, data science, "
        "artificial intelligence, and machine learning.",

    "How can I learn programming?":
        "Start with programming fundamentals, practice coding daily, "
        "build small projects, and gradually solve more complex problems."
}

questions = list(faq_data.keys())
answers = list(faq_data.values())

# ---------------- NLP MODEL ----------------

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    ngram_range=(1, 2)
)

faq_vectors = vectorizer.fit_transform(questions)

# ---------------- CHATBOT FUNCTION ----------------

def get_response(user_question):

    user_vector = vectorizer.transform([user_question])

    similarity_scores = cosine_similarity(
        user_vector,
        faq_vectors
    )[0]

    best_match_index = similarity_scores.argmax()
    confidence = similarity_scores[best_match_index]

    if confidence >= 0.20:
        return (
            answers[best_match_index],
            questions[best_match_index],
            confidence
        )

    return (
        "Sorry, I couldn't find a suitable answer. "
        "Please try asking about Python, AI, Machine Learning, "
        "Streamlit, Data Science, internships, GitHub, or NLP.",
        None,
        confidence
    )

# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! 👋 I'm your FAQ chatbot. "
                       "Ask me a question to get started!"
        }
    ]

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.header("ℹ️ About Chatbot")

    st.write(
        "This chatbot uses Natural Language Processing "
        "to match questions with predefined FAQs."
    )

    st.subheader("Technologies")
    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Scikit-learn")
    st.write("- TF-IDF")
    st.write("- Cosine Similarity")

    st.divider()

    st.subheader("Sample Questions")

    for question in questions:
        st.write("• " + question)

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Chat cleared! Ask me a new question."
            }
        ]
        st.rerun()

# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- USER INPUT ----------------

user_input = st.chat_input("Type your question here...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    response, matched_question, confidence = get_response(user_input)

    with st.chat_message("assistant"):

        st.markdown(response)

        if matched_question:
            st.caption(
                f"Matched FAQ: {matched_question} "
                f"| Similarity: {confidence:.2f}"
            )

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Developed for CodeAlpha Artificial Intelligence Internship | "
    "Task 2 - FAQ Chatbot"
)
