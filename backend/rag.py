import os
import json
from pathlib import Path
from typing import List, Optional
import chromadb
from chromadb.utils import embedding_functions

DOCS_DIR = Path(__file__).parent / "docs"
CHROMA_DIR = Path(__file__).parent / "chroma_db"


def get_chroma_client():
    CHROMA_DIR.mkdir(exist_ok=True)
    return chromadb.PersistentClient(path=str(CHROMA_DIR))


def get_embedding_function():
    api_key = os.getenv("ANTHROPIC_API_KEY", "")
    # Use sentence-transformers as fallback (no API needed for embeddings)
    return embedding_functions.DefaultEmbeddingFunction()


def get_or_create_collection(client: chromadb.ClientAPI):
    ef = get_embedding_function()
    try:
        collection = client.get_collection(
            name="bruce_docs",
            embedding_function=ef
        )
    except Exception:
        collection = client.create_collection(
            name="bruce_docs",
            embedding_function=ef,
            metadata={"hnsw:space": "cosine"}
        )
    return collection


def index_product_docs(products: list):
    """Index product information into ChromaDB for RAG."""
    client = get_chroma_client()
    collection = get_or_create_collection(client)

    documents = []
    metadatas = []
    ids = []

    for product in products:
        pid = str(product["id"])

        # Main product description
        doc_main = f"""Produto: {product['name']}
BU: {product['bu']}
Mercados: {', '.join(product['markets'])}
Horizontes: {', '.join(product['horizons'])}
Descrição: {product['brief_description']}
Segmentos: {', '.join(product['market_segments'])}
Responsável: {product['responsible']}
"""
        documents.append(doc_main)
        metadatas.append({"product_id": pid, "product_name": product["name"], "section": "overview"})
        ids.append(f"product_{pid}_overview")

        # Problem solved
        if product.get("problem_solved"):
            documents.append(f"Produto: {product['name']}\nProblema que resolve:\n{product['problem_solved']}")
            metadatas.append({"product_id": pid, "product_name": product["name"], "section": "problem"})
            ids.append(f"product_{pid}_problem")

        # Use cases
        if product.get("use_cases"):
            use_cases_text = "\n".join([f"- {uc}" for uc in product["use_cases"]])
            documents.append(f"Produto: {product['name']}\nCasos de uso:\n{use_cases_text}")
            metadatas.append({"product_id": pid, "product_name": product["name"], "section": "use_cases"})
            ids.append(f"product_{pid}_use_cases")

        # Solutions/offers
        if product.get("solutions"):
            solutions_text = "\n".join([
                f"- {s['name']}: {s['summary']}" for s in product["solutions"]
            ])
            documents.append(f"Produto: {product['name']}\nOfertas e soluções:\n{solutions_text}")
            metadatas.append({"product_id": pid, "product_name": product["name"], "section": "solutions"})
            ids.append(f"product_{pid}_solutions")

    # Add or update documents
    if documents:
        existing_ids = set(collection.get()["ids"])
        new_docs, new_metas, new_ids = [], [], []

        for doc, meta, doc_id in zip(documents, metadatas, ids):
            if doc_id not in existing_ids:
                new_docs.append(doc)
                new_metas.append(meta)
                new_ids.append(doc_id)

        if new_docs:
            collection.add(documents=new_docs, metadatas=new_metas, ids=new_ids)

    # Also index files in docs/ directory
    _index_doc_files(collection)


def _index_doc_files(collection):
    """Index documents from the docs/ directory."""
    if not DOCS_DIR.exists():
        return

    existing_ids = set(collection.get()["ids"])

    for file_path in DOCS_DIR.rglob("*"):
        if not file_path.is_file():
            continue

        file_id = f"file_{file_path.name}"
        if file_id in existing_ids:
            continue

        content = _read_file(file_path)
        if content:
            collection.add(
                documents=[content],
                metadatas=[{"source": str(file_path.name), "section": "document"}],
                ids=[file_id]
            )


def _read_file(file_path: Path) -> Optional[str]:
    """Read content from supported file types."""
    suffix = file_path.suffix.lower()

    try:
        if suffix in [".txt", ".md"]:
            return file_path.read_text(encoding="utf-8", errors="ignore")

        if suffix == ".pdf":
            from pypdf import PdfReader
            reader = PdfReader(str(file_path))
            return "\n".join(page.extract_text() or "" for page in reader.pages)

        if suffix == ".docx":
            from docx import Document
            doc = Document(str(file_path))
            return "\n".join(para.text for para in doc.paragraphs)

        if suffix in [".xlsx", ".xls"]:
            import openpyxl
            wb = openpyxl.load_workbook(str(file_path), read_only=True, data_only=True)
            texts = []
            for sheet_name in wb.sheetnames:
                ws = wb[sheet_name]
                texts.append(f"=== Aba: {sheet_name} ===")
                for row in ws.iter_rows(values_only=True):
                    row_text = " | ".join(str(v) for v in row if v is not None)
                    if row_text.strip():
                        texts.append(row_text)
            return "\n".join(texts)

    except Exception as e:
        print(f"Error reading {file_path}: {e}")

    return None


def query_rag(query: str, product_name: Optional[str] = None, n_results: int = 5) -> List[str]:
    """Query the RAG collection and return relevant documents."""
    client = get_chroma_client()
    collection = get_or_create_collection(client)

    count = collection.count()
    if count == 0:
        return []

    where = None
    if product_name:
        where = {"product_name": product_name}

    try:
        results = collection.query(
            query_texts=[query],
            n_results=min(n_results, count),
            where=where
        )
        return results["documents"][0] if results["documents"] else []
    except Exception as e:
        print(f"RAG query error: {e}")
        return []


def reindex_all(products: list):
    """Delete collection and reindex everything."""
    client = get_chroma_client()
    try:
        client.delete_collection("bruce_docs")
    except Exception:
        pass
    collection = get_or_create_collection(client)
    index_product_docs(products)
