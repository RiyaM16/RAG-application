import PyPDF2
import os
from generateEmbeddings import generate_embeddings
from storeEmbeddings import persistToChroma

def extract_text_from_pdf(pdf_path):
    with open(pdf_path, 'rb') as file:
        reader = PyPDF2.PdfFileReader(file)
        text = ''
        print(pdf_path+'='+str(reader.numPages))
        for page_num in range(reader.numPages):
            page = reader.getPage(page_num)
            text += page.extract_text()
    return text

pdf_directory = 'C:/Users/Riya Menon/Cerebra/pdfs/'
pdf_texts = {}

for filename in os.listdir(pdf_directory):
    if filename.endswith('.pdf'):
        pdf_path = os.path.join(pdf_directory, filename)
        pdf_texts[filename] = extract_text_from_pdf(pdf_path)

pdf_embeddings = generate_embeddings(pdf_texts)
# persistToChroma(pdf_embeddings)