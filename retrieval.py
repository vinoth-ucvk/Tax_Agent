import os
from dotenv import load_dotenv
from sqlalchemy import create_engine,text
from sentence_transformers import SentenceTransformer

load_dotenv()

DB_URL = os.getenv(
    "DB_URL"
)

engine = create_engine(
    DB_URL
)

embedding_model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)


def search_pdf(query: str, limit: int = 3) -> str:

    query_vector = embedding_model.encode(
        query
    ).tolist()

    sql = """
    SELECT
        page_number,
        content
    FROM pdf_chunks
    ORDER BY embedding <=> CAST(:vector AS vector)
    LIMIT :limit
    """

    with engine.connect() as conn:

        rows = conn.execute(
            text(sql),
            {
                "vector": query_vector,
                "limit": limit
            }
        ).fetchall()

    chunks = []

    for row in rows:

        chunks.append(
            f"""
PAGE {row.page_number}

{row.content}
"""
        )

    result = "\n".join(chunks)

    print("\n=== Retrieved Context ===")
    print(result)
    print("=========================\n")

    return result