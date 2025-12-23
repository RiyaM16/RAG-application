import chromadb
from chromadb.config import Settings


def persistToChroma(pdf_embeddings):
    # Initialize Chroma client
    client = chromadb.Client(Settings(persist_directory="Chroma"))

    # Create a collection
    collection = client.create_collection(name="pdf_embeddings")

    # Add embeddings to the collection
    for filename, embedding in pdf_embeddings.items():
        collection.add(
            ids=[filename],
            embeddings=embedding.tolist(),
            metadatas=[{"filename": filename}]
        )
