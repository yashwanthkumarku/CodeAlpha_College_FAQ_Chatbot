
import streamlit as st

from src.chatbot import (
    load_faqs,
    train_chatbot,
    get_answer
)

# Page configuration
st.set_page_config(
    page_title="GCST College FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #f5f7fb;
}

h1 {
    color: #174477;
}

.stChatMessage {
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# Chatbot initialization
@st.cache_resource
def initialize_chatbot():
    faqs = load_faqs()
    vectorizer, faq_vectors = train_chatbot(faqs)
    return faqs, vectorizer, faq_vectors

faqs, vectorizer, faq_vectors = initialize_chatbot()

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.title("🎓 GCST")
    st.subheader("College Information")

    st.write("📍 Mysuru, Karnataka")
    st.write("📚 BCA, BBA, B.Com, B.Sc")
    st.write("🏫 Established in 2015")

    st.divider()

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    st.caption("Greenfield College of Science and Technology")

# Main heading
st.title("🎓 College FAQ Assistant")

st.write(
    "Welcome to Greenfield College of Science "
    "and Technology!"
)

st.info(
    "Ask me about admissions, courses, fees, "
    "scholarships and college facilities."
)

# Suggested questions
st.subheader("💡 Suggested Questions")

suggestions = [
    "Where is the college located?",
    "Which courses are available?",
    "Is hostel facility available?",
    "Are scholarships available?"
]

cols = st.columns(2)

for i, question in enumerate(suggestions):
    if cols[i % 2].button(question, key=f"suggestion_{i}"):
        st.session_state.pending_question = question

st.divider()

# Display conversation
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

        if "score" in message:
            st.caption(
                f"Matching score: {message['score']:.2f}"
            )

# Chat input
user_question = st.chat_input("Ask your question...")

# Handle suggested or typed question
if user_question or "pending_question" in st.session_state:

    question = user_question

    if "pending_question" in st.session_state:
        question = st.session_state.pop("pending_question")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        answer, score = get_answer(
            question,
            faqs,
            vectorizer,
            faq_vectors
        )

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "score": score
        })

        st.rerun()
