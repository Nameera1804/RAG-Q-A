from langchain_community.document_loaders import PyPDFLoader
import os
from pathlib import Path

#Loading PDF using PyPDF loader
FOLDER_PATH=Path(r"C:/Users/nameera.zuha/OneDrive - SLK SOFTWARE PRIVATE LIMITED/Documents/RAG Q&A/data")


def load_pdf(FOLDER_PATH):
    all_docs=[]
    for pdf_file in FOLDER_PATH.glob("*.pdf"):
        try:
            loader = PyPDFLoader(str(pdf_file))
            docs=loader.load()
            print("Loaded:",pdf_file.name)
            print("pages extracted:",len(docs))
            all_docs.extend(docs)
        except Exception as e:
            print(f"failed to load pdf{pdf_file.name:}{e}")
        
    print("Total loaded pdf:",len(all_docs))
    return all_docs

load_pdf(FOLDER_PATH)
        
# # print(all_docs[29])


#Chunking part





    
