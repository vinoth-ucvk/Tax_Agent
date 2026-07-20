import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sentence_transformers import SentenceTransformer

load_dotenv()

DB_URL = os.getenv(
    "DB_URL"
)

engine = create_engine(
    DB_URL
)
query = "UMAP—Uniform Manifold Approximation and Projection for Dimension Reduction"

embedding_model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

query_vector = embedding_model.encode(
    query
).tolist()

with engine.connect() as conn:

    results = conn.execute(
        text("""
            SELECT
                page_number,
                content
            FROM pdf_chunks
            ORDER BY
                embedding <=> CAST(:vector AS vector)
            LIMIT 2
        """),
        {
            "vector": query_vector
        }
    )

    for row in results:
        print(f"\nPage: {row.page_number}")
        print(row.content)