from langchain_community.document_loaders import TextLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

import re

print("Loading models... please wait")

# Load documents
loader = TextLoader("data.txt")
documents = loader.load()

print("\n[DEBUG] Loaded Documents:\n", documents)

# Create embeddings
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Store in FAISS
db = FAISS.from_documents(documents, embeddings)


# 🔥 CLEAN TEXT FUNCTION
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)  # remove punctuation
    return text


# 🔥 HANDLE MULTIPLE QUESTIONS
def split_questions(query):
    return [q.strip() for q in query.split("?") if q.strip()]


# Query function
def ask_question(query):

    queries = split_questions(query)
    answers = []

    for q in queries:
        docs = db.similarity_search(q, k=3)

        if not docs:
            answers.append("No relevant information found.")
            continue

        # Extract sentences
        sentences = []
        for doc in docs:
            sentences.extend(doc.page_content.split("\n"))

        # Clean query
        stopwords = {"what", "is", "the", "a", "an", "of", "in"}
        query_words = [
            w for w in clean_text(q).split() if w not in stopwords
        ]

        # Score sentences
        best_sentence = ""
        max_score = 0

        for s in sentences:
            s_clean = clean_text(s)
            score = sum(word in s_clean for word in query_words)

            if score > max_score:
                max_score = score
                best_sentence = s

        if not best_sentence:
            best_sentence = sentences[0]

        print("\n[DEBUG] Best Matched Context:\n", best_sentence)

        answers.append(best_sentence.strip())

    return "\n\n".join(answers)


# Run
if __name__ == "__main__":
    print("RAG system started...\n")

    while True:
        try:
            query = input("Ask something: ")
            answer = ask_question(query)
            print("\nAnswer:\n", answer, "\n")

        except KeyboardInterrupt:
            print("\nExiting...")
            break

        except Exception as e:
            print("Error:", e)