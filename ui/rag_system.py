from sentence_transformers import SentenceTransformer
from transformers import pipeline
import faiss
import numpy as np

# Your existing knowledge base
documents = [
    "Python is a programming language.",
    "The Eiffel Tower is located in Paris, France.",
    "Machine Learning is a part of Artificial Intelligence.",
    "New Delhi is the capital of India."
]

# Load models (this will happen once when imported)
print("Loading RAG models...")
embedder = SentenceTransformer('all-MiniLM-L6-v2')
doc_embeddings = embedder.encode(documents)

# Create FAISS index
dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(doc_embeddings))

# Load generator
generator = pipeline("text2text-generation", model="google/flan-t5-base")
print("RAG models loaded successfully!")

def process_query(query):
    """
    Main function that processes a query through your RAG system
    
    Args:
        query (str): User's question
        
    Returns:
        tuple: (retrieved_docs, generated_answer)
    """
    # Step 1: Embed the query
    query_embedding = embedder.encode([query])
    
    # Step 2: Retrieve top documents
    top_k = 2
    D, I = index.search(query_embedding, top_k)
    retrieved_docs = [documents[i] for i in I[0]]
    
    # Step 3: Generate answer
    input_text = query + "\n" + "\n".join(retrieved_docs)
    response = generator(input_text, max_length=100, do_sample=False)
    generated_answer = response[0]['generated_text']
    
    return retrieved_docs, generated_answer

# Optional: Add more functions if needed
def get_all_documents():
    """Return all documents in the knowledge base"""
    return documents

def get_model_info():
    """Return information about loaded models"""
    return {
        "embedder": "all-MiniLM-L6-v2",
        "generator": "google/flan-t5-base",
        "index_type": "FAISS IndexFlatL2",
        "num_documents": len(documents)
    }