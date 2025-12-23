from transformers import AutoTokenizer, AutoModel
import torch
from huggingface_hub import login
login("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")
print("Logged in")
# Load pre-trained model and tokenizer
tokenizer = AutoTokenizer.from_pretrained('meta-llama/Meta-Llama-3.1-8B')
model = AutoModel.from_pretrained('meta-llama/Meta-Llama-3.1-8B')

def get_embedding_for_text(text):
    inputs = tokenizer(text, return_tensors='pt', truncation=True, padding=True, max_length=512)
    with torch.no_grad():
        outputs = model(**inputs)
    embeddings = outputs.last_hidden_state.mean(dim=1)
    return embeddings

def generate_embeddings(pdf_texts):
    pdf_embeddings = {}
    print("Generating embeddings")
    for filename, text in pdf_texts.items():
        pdf_embeddings[filename] = get_embedding_for_text(text)
    return pdf_embeddings
