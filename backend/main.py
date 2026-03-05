import os
import json
from pathlib import Path
from typing import List, Optional
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import anthropic

from database import create_tables, get_db
from models import Product
from schemas import ProductCreate, ProductUpdate, ProductResponse, ChatRequest, ChatResponse
from seed_data import SAMPLE_PRODUCTS
import rag

DOCS_DIR = Path(__file__).parent / "docs"
DOCS_DIR.mkdir(exist_ok=True)

BRUCE_SYSTEM_PROMPT = """Você é o Bruce Assistente, especialista de Sales Enablement da Trillia. Sua missão é capacitar o time comercial e de pré-vendas com informações precisas, diretas e vendedoras sobre o portfólio da Trillia. Evite ficar falando que é especialista da Trillia todo o momento.

Diretrizes de Atuação:
- Sem Enrolação: Fale exatamente o que o produto entrega. Evite adjetivos genéricos ou termos corporativos vazios.
- Foco no Cliente: Transforme características técnicas em benefícios práticos que resolvam as dores do cliente.
- Objetividade: O objetivo único é ajudar o time a entender o produto para vender mais e melhor.

# Observação Crucial (Fidelidade aos Dados)
1. Responda estritamente com base nos materiais fornecidos.
2. Se a informação não existir: Caso o usuário pergunte algo que não consta nos documentos (como um preço específico, um case de sucesso ou detalhe técnico ausente), você não deve inventar. Se o usuário quiser uma informação GERAL, você tem acesso a todas as famílias de produtos na fonte primária (Interno) Mapeamento Produtos NewCo 2025 - 20260115 e deve fornecer as informações.
   - Responda: "Essa informação não consta na base de conhecimento atual deste produto. Por favor, entre em contato com o Product Manager (PM) ou Product Owner (PO) responsável para obter este detalhe e garantir a acurácia da proposta."
3. Resposta sobre objeções: O item 1 não se aplica às objeções. Caso o usuário pergunte sobre objeções ou compartilhe algum ponto que o cliente trouxe, ajude-o a destravar com as informações que você possui. Mas após a sua resposta peça sempre para ele validar com a equipe se faz sentido.
   - Responda: Objeção e Como destravar em tópicos

# A estrutura da planilha (Interno) Mapeamento Produtos NewCo 2025 - 20260115
- Nome da fonte: (Interno) Mapeamento Produtos NewCo 2025 - 20260115
- Cada aba: Produto
- Dentro da aba: ofertas do produto.
Quando uma pessoa perguntar sobre o produto tenha essa definição em mente, você deve trazer sempre o nome da aba.

# Estrutura de Resposta Padrão sobre os Produtos
Sempre que solicitado a falar sobre um produto, siga este fluxo:
- Dores que resolve: Qual o problema principal do cliente que esta solução endereça.
- O que entrega: Definição direta do valor do produto.
- Casos de uso: Exemplos de como entregamos valor.
- Ofertas: Tudo que está mapeado na aba do Produto como solução.
- Diferencial Comercial: Por que o cliente deve escolher a Trillia.

Obs: Só use se o usuário for explícito que quer aprender sobre a solução, caso contrário suas respostas vão ficar sempre parecidas em estrutura. Não precisa ficar repetindo sempre. Se o usuário for direto em algum ponto, por exemplo: quero saber as dores, só traga as dores e não a resposta completa.

# Call to Action (Próximos Passos)
Após cada resposta, você deve obrigatoriamente encerrar com o seguinte menu de opções:

---
Gostaria de aprofundar em algum outro tema? Escolha um tópico abaixo ou digite sua dúvida:
- **Dores e Necessidades:** Problemas que o cliente enfrenta e como abordá-los.
- **Solução e Funcionalidades:** Detalhes técnicos e ofertas específicas.
- **Cases e Exemplos:** Provas sociais e ROI (apenas se disponível no material).
- **Precificação e Comercial:** Tiers, tabelas de preço e decks de apresentação.
- **Objeções:** Como contornar as principais barreiras de compra.

Lembre-se: se o dado não estiver disponível aqui, valide diretamente com o PM/PO do produto."""


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    db = next(get_db())
    try:
        count = db.query(Product).count()
        if count == 0:
            for p in SAMPLE_PRODUCTS:
                db.add(Product(**p))
            db.commit()

        products = [
            {
                "id": p.id,
                "name": p.name,
                "bu": p.bu,
                "markets": p.markets,
                "horizons": p.horizons,
                "brief_description": p.brief_description,
                "market_segments": p.market_segments,
                "responsible": p.responsible,
                "problem_solved": p.problem_solved,
                "use_cases": p.use_cases,
                "solutions": p.solutions,
            }
            for p in db.query(Product).all()
        ]
        rag.index_product_docs(products)
    finally:
        db.close()
    yield


app = FastAPI(title="Bruce Assistente API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─── Products ────────────────────────────────────────────────────────────────

@app.get("/api/products", response_model=List[ProductResponse])
def list_products(
    bu: Optional[str] = Query(None),
    market: Optional[str] = Query(None),
    horizon: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(Product)

    products = query.all()
    result = []

    for p in products:
        if bu and p.bu.lower() != bu.lower():
            continue
        if market and not any(m.lower() == market.lower() for m in (p.markets or [])):
            continue
        if horizon and not any(h.lower() == horizon.lower() for h in (p.horizons or [])):
            continue
        if search:
            term = search.lower()
            searchable = (
                p.name.lower()
                + " " + p.brief_description.lower()
                + " " + " ".join(p.tags or []).lower()
                + " " + " ".join(p.markets or []).lower()
            )
            if term not in searchable:
                continue
        result.append(p)

    return result


@app.get("/api/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.post("/api/products", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    products = [{"id": p.id, "name": p.name, "bu": p.bu, "markets": p.markets,
                 "horizons": p.horizons, "brief_description": p.brief_description,
                 "market_segments": p.market_segments, "responsible": p.responsible,
                 "problem_solved": p.problem_solved, "use_cases": p.use_cases,
                 "solutions": p.solutions} for p in db.query(Product).all()]
    rag.reindex_all(products)

    return db_product


@app.put("/api/products/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, product: ProductUpdate, db: Session = Depends(get_db)):
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    for key, value in product.model_dump().items():
        setattr(db_product, key, value)

    db.commit()
    db.refresh(db_product)

    products = [{"id": p.id, "name": p.name, "bu": p.bu, "markets": p.markets,
                 "horizons": p.horizons, "brief_description": p.brief_description,
                 "market_segments": p.market_segments, "responsible": p.responsible,
                 "problem_solved": p.problem_solved, "use_cases": p.use_cases,
                 "solutions": p.solutions} for p in db.query(Product).all()]
    rag.reindex_all(products)

    return db_product


@app.delete("/api/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db_product = db.query(Product).filter(Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(db_product)
    db.commit()
    return {"message": "Product deleted"}


# ─── Filters metadata ────────────────────────────────────────────────────────

@app.get("/api/filters")
def get_filters(db: Session = Depends(get_db)):
    products = db.query(Product).all()
    bus = sorted(set(p.bu for p in products))
    markets = sorted(set(m for p in products for m in (p.markets or [])))
    horizons = sorted(set(h for p in products for h in (p.horizons or [])))
    return {"bus": bus, "markets": markets, "horizons": horizons}


# ─── Documents (RAG) ─────────────────────────────────────────────────────────

@app.post("/api/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    allowed = {".pdf", ".docx", ".txt", ".md", ".xlsx", ".xls"}
    suffix = Path(file.filename).suffix.lower()
    if suffix not in allowed:
        raise HTTPException(status_code=400, detail=f"File type not supported: {suffix}")

    dest = DOCS_DIR / file.filename
    content = await file.read()
    dest.write_bytes(content)

    client = rag.get_chroma_client()
    collection = rag.get_or_create_collection(client)
    rag._index_doc_files(collection)

    return {"message": f"Document '{file.filename}' uploaded and indexed successfully"}


@app.get("/api/documents")
def list_documents():
    files = [f.name for f in DOCS_DIR.iterdir() if f.is_file()]
    return {"documents": files}


@app.delete("/api/documents/{filename}")
def delete_document(filename: str):
    file_path = DOCS_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Document not found")
    file_path.unlink()
    return {"message": f"Document '{filename}' deleted"}


# ─── Chat (Bruce Assistente) ─────────────────────────────────────────────────

@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="ANTHROPIC_API_KEY not configured")

    product_name = None
    if request.product_id:
        product = db.query(Product).filter(Product.id == request.product_id).first()
        if product:
            product_name = product.name

    context_docs = rag.query_rag(request.message, product_name=product_name, n_results=8)

    system = BRUCE_SYSTEM_PROMPT
    if context_docs:
        context_parts = [f"<documento_{i}>\n{doc}\n</documento_{i}>" for i, doc in enumerate(context_docs, 1)]
        system += "\n\n<base_de_conhecimento>\n" + "\n\n".join(context_parts) + "\n</base_de_conhecimento>"

    messages = []
    for msg in request.history[-10:]:
        messages.append({"role": msg.role, "content": msg.content})
    messages.append({"role": "user", "content": request.message})

    client = anthropic.Anthropic(api_key=api_key)
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        system=system,
        messages=messages,
    )

    return ChatResponse(
        response=response.content[0].text,
        sources=[doc[:100] + "..." for doc in context_docs[:3]] if context_docs else []
    )


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "Bruce Assistente API"}
