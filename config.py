from langchain_community.document_loaders import PyPDFLoader

def load_pdfs(folder_path):
    all_docs = []

    for pdf_file in folder_path.glob("**/*.pdf"):
        try:
            loader = PyPDFLoader(str(pdf_file))
            docs = loader.load()

            print(f"Loaded: {pdf_file.name}")
            print(f"Pages extracted: {len(docs)}")

            all_docs.extend(docs)

        except Exception as e:
            print(f"Failed to load {pdf_file.name}: {e}")

    print(f"\nTotal pages loaded: {len(all_docs)}")
    return all_docs
