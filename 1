import hashlib

from config import (
    KNOWLEDGE_DIR,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    get_collection,
    get_embeddings
)


def chunk_text(text):
    chunks = []
    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = end - CHUNK_OVERLAP

    return chunks


def ingest_documents():
    collection = get_collection()

    files = sorted(
        file
        for file in KNOWLEDGE_DIR.rglob("*")
        if file.is_file()
        and file.suffix.lower() in {".md", ".txt"}
    )

    active_sources = set()
    total_chunks = 0

    for file in files:
        source = str(
            file.relative_to(KNOWLEDGE_DIR)
        )

        active_sources.add(source)

        content = file.read_text(
            encoding="utf-8"
        )

        chunks = chunk_text(content)

        print(f"Indexing: {source}")

        if not chunks:
            collection.delete(
                where={"source": source}
            )
            continue

        ids = [
            hashlib.sha256(
                f"{source}:{i}:{chunk}".encode()
            ).hexdigest()
            for i, chunk in enumerate(chunks)
        ]

        embeddings = get_embeddings(chunks)

        metadatas = [
            {
                "source": source,
                "chunk": i
            }
            for i in range(len(chunks))
        ]

        old_ids = collection.get(
            where={"source": source},
            include=[]
        )["ids"]

        collection.upsert(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas
        )

        stale_ids = list(
            set(old_ids) - set(ids)
        )

        if stale_ids:
            collection.delete(ids=stale_ids)

        total_chunks += len(chunks)

    existing = collection.get(
        include=["metadatas"]
    )

    removed_ids = [
        doc_id
        for doc_id, metadata in zip(
            existing["ids"],
            existing["metadatas"]
        )
        if metadata["source"] not in active_sources
    ]

    if removed_ids:
        collection.delete(ids=removed_ids)

    print("\nIngestion completed")
    print(f"Documents: {len(files)}")
    print(f"Chunks indexed: {total_chunks}")
    print(f"Database records: {collection.count()}")


if __name__ == "__main__":
    ingest_documents()

