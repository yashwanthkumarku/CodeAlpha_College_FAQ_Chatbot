
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.preprocessing import clean_text


def load_faqs():
    return pd.read_csv("data/faqs.csv")


def train_chatbot(faq_data):
    questions = faq_data["question"].apply(clean_text)

    vectorizer = TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),
        stop_words=None
    )

    faq_vectors = vectorizer.fit_transform(questions)

    return vectorizer, faq_vectors

def get_answer(user_question, faq_data, vectorizer, faq_vectors):

    cleaned_question = clean_text(user_question)

    question_vector = vectorizer.transform(
        [cleaned_question]
    )

    similarity_scores = cosine_similarity(
        question_vector,
        faq_vectors
    )

    best_match_index = similarity_scores.argmax()
    best_score = similarity_scores[0][best_match_index]

    if best_score < 0.35:
        return (
            "Sorry, I couldn't find a relevant answer. "
            "Please try another question.",
            best_score
        )

    answer = faq_data.iloc[best_match_index]["answer"]

    return answer, best_score
