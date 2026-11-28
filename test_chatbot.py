
from src.chatbot import load_faqs, train_chatbot, get_answer

# Load FAQ data
faqs = load_faqs()

# Train the TF-IDF model
vectorizer, faq_vectors = train_chatbot(faqs)

# Ask a question
question = question = question = "Tell me about the hostel facilities."

answer, score = get_answer(
    question,
    faqs,
    vectorizer,
    faq_vectors
)

print("Question:", question)
print("Answer:", answer)
print("Similarity Score:", round(score, 3))
