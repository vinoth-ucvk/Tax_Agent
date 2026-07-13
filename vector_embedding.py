import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

load_dotenv()

DB_URL = os.getenv(
    "DB_URL"
)

engine = create_engine(
    DB_URL
)


# Embedding model
embedding_model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

# PDF loader
loader = PyPDFLoader("tax_m.pdf")

# Text splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

with engine.begin() as conn:

    # Process one page at a time
    for page_doc in loader.lazy_load():

        page_number = page_doc.metadata.get("page", 0)

        # Split current page into chunks
        chunks = splitter.split_documents([page_doc])

        # Get chunk texts
        texts = [chunk.page_content for chunk in chunks]

        # Batch embedding for this page
        embeddings = embedding_model.encode(
            texts,
            batch_size=32,
            show_progress_bar=False
        )

        # Store each chunk
        for chunk, embedding in zip(chunks, embeddings):

            conn.execute(
                text("""
                    INSERT INTO pdf_chunks
                    (
                        source_file,
                        page_number,
                        content,
                        embedding
                    )
                    VALUES
                    (
                        :source_file,
                        :page_number,
                        :content,
                        :embedding
                    )
                """),
                {
                    "source_file": "python_guide.pdf",
                    "page_number": page_number,
                    "content": chunk.page_content,
                    "embedding": embedding.tolist()
                }
            )

print("PDF indexed successfully.")