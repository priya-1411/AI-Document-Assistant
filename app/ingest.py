import sys
from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.config import store

def load_file(path: Path) -> list[Document]:
    if path.suffix.lower() == ".pdf":
        pages = [p.extract_text() or "" for p in PdfReader(path).pages]
    else:
        pages = [path.read_text(encoding="utf-8")]
    return [
        Document(page_content=text, metadata={"source": path.name, "page": i})
        for i, text in enumerate(pages, start=1)
        if text.strip()
    ]

def ingest(path: Path) -> int:
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=150)
    chunks = splitter.split_documents(load_file(path))
    if not chunks:
        raise ValueError("No text found. Scanned PDFs need OCR.")

    # Replace old chunks if the same file is uploaded again
    old_ids = store.get(where={"source": path.name})["ids"]
    if old_ids:
        store.delete(ids=old_ids)

    ids = [f"{path.name}-{i}" for i in range(len(chunks))]
    store.add_documents(chunks, ids=ids)
    return len(chunks)

if __name__ == "__main__":
    print(ingest(Path(sys.argv[1])), "chunks stored")