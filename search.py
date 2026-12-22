
import json
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

# Load FAQ dataset
file_path = Path(__file__).with_name("faqs.json")

with open(file_path, "r", encoding="utf-8") as file:
    faq_data = json.load(file)

# Extract questions and answers
questions = [faq["question"] for faq in faq_data]
answers = [faq["answer"] for faq in faq_data]

# Load pretrained model and generate embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")
faq_embeddings = model.encode(questions)

# Prepare TF-IDF vectors
vectorizer = TfidfVectorizer()
faq_tfidf = vectorizer.fit_transform(questions)

# Display search results
def display_results(similarity_scores, top_k=3):
    top_indices = np.argsort(similarity_scores)[::-1][:top_k]

    for rank, index in enumerate(top_indices, start=1):
        print(f"Rank {rank}")
        print("Question:", questions[index])
        print("Answer:", answers[index])
        print(f"Similarity Score: {similarity_scores[index]:.2f}")
        print("-" * 50)

# Semantic search
def semantic_search(query, top_k=3):
    query_embedding = model.encode([query])
    similarity_scores = cosine_similarity(
        query_embedding, faq_embeddings
    )[0]

    display_results(similarity_scores, top_k)

# Keyword search
def keyword_search(query, top_k=3):
    query_tfidf = vectorizer.transform([query])
    similarity_scores = cosine_similarity(
        query_tfidf, faq_tfidf
    )[0]

    display_results(similarity_scores, top_k)

# Interactive search system
if __name__ == "__main__":
    print("Welcome to Smart FAQ Search!")
    print("Type 'exit' to stop searching.")

    while True:
        query = input("\nEnter your question: ")

        if query.lower().strip() == "exit":
            print("Thank you for using Smart FAQ Search!")
            break

        if not query.strip():
            print("Please enter a valid question.")
            continue

        print("\nKEYWORD SEARCH:\n")
        keyword_search(query)

        print("\nSEMANTIC SEARCH:\n")
        semantic_search(query)
