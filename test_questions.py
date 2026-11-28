
from src.chatbot import load_faqs, train_chatbot, get_answer

faqs = load_faqs()

vectorizer, faq_vectors = train_chatbot(faqs)

questions = [
    "Where is the college?",
    "Tell me about BCA course",
    "Are hostels available?",
    "Can students get scholarships?",
    "Who won the cricket world cup?"
]

for question in questions:

    answer, score = get_answer(
        question,
        faqs,
        vectorizer,
        faq_vectors
    )

    print("\nQuestion:", question)
    print("Answer:", answer)
    print("Similarity:", round(score, 3))
    print("-" * 50)
