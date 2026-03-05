import os
import json
from pathlib import Path
from typing import List, Optional, Tuple
import chromadb
from chromadb.utils import embedding_functions

DOCS_DIR = Path(__file__).parent / "docs"
CHROMA_DIR = Path(__file__).parent / "chroma_db"
COLLECTION_NAME = "bruce_docs_v2"


def get_chroma_client():
    CHROMA_DIR.mkdir(exist_ok=True)
    return chromadb.PersistentClient(path=str(CHROMA_DIR))


def get_embedding_function():
    # paraphrase-multilingual-MiniLM-L12-v2 has native Portuguese support
    try:
        return embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="paraphrase-multilingual-MiniLM-L12-v2"
        )
    except Exception:
        return embedding_functions.DefaultEmbeddingFunction()


def get_or_create_collection(client: chromadb.ClientAPI):
    ef = get_embedding_function()
    try:
        collection = client.get_collection(
            name=COLLECTION_NAME,
            embedding_function=ef
        )
    except Exception:
        collection = client.create_collection(
            name=COLLECTION_NAME,
            embedding_function=ef,
            metadata={"hnsw:space": "cosine"}
        )
    return collection


def _build_product_chunks(product: dict) -> Tuple[list, list, list]:
    """Build enriched document chunks for a product. Returns (documents, metadatas, ids)."""
    documents, metadatas, ids = [], [], []
    pid = str(product["id"])
    name = product["name"]
    base_meta = {"product_id": pid, "product_name": name}

    # 1. Overview — identity + positioning
    tags_str = ", ".join(product.get("tags", []) or [])
    doc_overview = f"""# {name}

BU: {product['bu']}
Mercados: {', '.join(product['markets'])}
Horizontes: {', '.join(product['horizons'])}
Descrição: {product['brief_description']}
Segmentos: {', '.join(product['market_segments'])}
Responsável: {product['responsible']} ({product.get('responsible_email', '')})
Tags: {tags_str}"""
    documents.append(doc_overview)
    metadatas.append({**base_meta, "section": "overview"})
    ids.append(f"product_{pid}_overview")

    # 2. Problem solved — pain points
    if product.get("problem_solved"):
        doc_problem = f"""# {name} — Problema que Resolve

{product['problem_solved']}"""
        documents.append(doc_problem)
        metadatas.append({**base_meta, "section": "problem"})
        ids.append(f"product_{pid}_problem")

    # 3. Use cases — concrete examples of value delivery
    if product.get("use_cases"):
        use_cases_text = "\n".join([f"- {uc}" for uc in product["use_cases"]])
        doc_use_cases = f"""# {name} — Casos de Uso

{use_cases_text}"""
        documents.append(doc_use_cases)
        metadatas.append({**base_meta, "section": "use_cases"})
        ids.append(f"product_{pid}_use_cases")

    # 4. Solutions — enriched with all available fields
    if product.get("solutions"):
        solution_blocks = []
        for s in product["solutions"]:
            block = f"## {s['name']}\n{s['summary']}"
            if s.get("features"):
                block += "\nFuncionalidades: " + ", ".join(s["features"])
            if s.get("price_range"):
                block += f"\nFaixa de Preço: {s['price_range']}"
            if s.get("ideal_for"):
                block += f"\nIdeal para: {s['ideal_for']}"
            solution_blocks.append(block)
        doc_solutions = f"""# {name} — Ofertas e Soluções

{chr(10).join(solution_blocks)}"""
        documents.append(doc_solutions)
        metadatas.append({**base_meta, "section": "solutions"})
        ids.append(f"product_{pid}_solutions")

    # 5. Differential — positioning and why choose Trillia
    diff_parts = []
    if product.get("market_segments"):
        diff_parts.append(f"Segmentos-alvo: {', '.join(product['market_segments'])}")
    if product.get("horizons"):
        diff_parts.append(f"Horizonte de maturidade: {', '.join(product['horizons'])}")
    if product.get("bu"):
        diff_parts.append(f"Business Unit: {product['bu']}")
    if product.get("markets"):
        diff_parts.append(f"Mercados atendidos: {', '.join(product['markets'])}")
    if diff_parts:
        doc_diff = f"""# {name} — Posicionamento e Diferencial Comercial

{chr(10).join(diff_parts)}

Produto da família Trillia especializado para os mercados de {', '.join(product['markets'])}."""
        documents.append(doc_diff)
        metadatas.append({**base_meta, "section": "differential"})
        ids.append(f"product_{pid}_differential")

    return documents, metadatas, ids


def index_product_docs(products: list):
    """Index product information into ChromaDB for RAG."""
    client = get_chroma_client()
    collection = get_or_create_collection(client)

    all_docs, all_metas, all_ids = [], [], []
    for product in products:
        docs, metas, pids = _build_product_chunks(product)
        all_docs.extend(docs)
        all_metas.extend(metas)
        all_ids.extend(pids)

    if all_docs:
        existing_ids = set(collection.get()["ids"])
        new_docs, new_metas, new_ids = [], [], []

        for doc, meta, doc_id in zip(all_docs, all_metas, all_ids):
            if doc_id not in existing_ids:
                new_docs.append(doc)
                new_metas.append(meta)
                new_ids.append(doc_id)

        if new_docs:
            collection.add(documents=new_docs, metadatas=new_metas, ids=new_ids)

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


# Section display order for deterministic context building
_SECTION_ORDER = {
    "overview": 0,
    "problem": 1,
    "use_cases": 2,
    "solutions": 3,
    "differential": 4,
    "document": 5,
}


def query_rag(query: str, product_name: Optional[str] = None, n_results: int = 8) -> List[str]:
    """Query the RAG collection and return relevant documents.

    Strategy:
    - With product_name: fetch ALL chunks for that product in logical order.
      Guarantees complete context regardless of query phrasing.
    - Without product_name: semantic similarity search across all products (top n_results).
    """
    client = get_chroma_client()
    collection = get_or_create_collection(client)

    count = collection.count()
    if count == 0:
        return []

    try:
        if product_name:
            # Retrieve ALL chunks for the selected product — complete context guaranteed
            result = collection.get(
                where={"product_name": product_name},
                include=["documents", "metadatas"]
            )
            docs = result.get("documents", [])
            metas = result.get("metadatas", []) or []

            if not docs:
                return []

            # Sort by logical section order (overview → problem → use_cases → solutions → differential)
            paired = sorted(
                zip(docs, metas),
                key=lambda x: _SECTION_ORDER.get(x[1].get("section", ""), 9)
            )
            return [doc for doc, _ in paired]

        else:
            # General query: semantic similarity across all products
            results = collection.query(
                query_texts=[query],
                n_results=min(n_results, count),
            )
            return results["documents"][0] if results["documents"] else []

    except Exception as e:
        print(f"RAG query error: {e}")
        return []


def reindex_all(products: list):
    """Delete collection and reindex everything from scratch."""
    client = get_chroma_client()
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    get_or_create_collection(client)
    index_product_docs(products)
