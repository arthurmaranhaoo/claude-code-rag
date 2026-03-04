# Bruce Assistente

Ferramenta de Sales Enablement para indexar e consultar o portfólio de produtos da Trillia.

## Funcionalidades

- **Catálogo de Produtos** — Cards com informações completas: BU, mercados, horizontes, responsável, casos de uso e soluções
- **Filtros** — Por BU, Mercado, Horizonte (H1/H2/H3) e busca por texto
- **Visualização** — Alterna entre grade e lista
- **Bruce Assistente** — Agente de IA com persona de Sales Enablement, integrado com RAG sobre os documentos do portfólio
- **RAG** — Upload de documentos (PDF, DOCX, XLSX, TXT, MD) que alimentam automaticamente a base de conhecimento do Bruce

## Estrutura

```
bruce-assistente/
├── backend/          # FastAPI + SQLite + ChromaDB
│   ├── main.py       # API principal
│   ├── rag.py        # Pipeline RAG
│   ├── models.py     # Modelos SQLAlchemy
│   ├── seed_data.py  # Dados de exemplo
│   └── docs/         # Pasta para documentos do RAG
└── frontend/         # React + Vite + Tailwind CSS
    └── src/
        ├── components/
        ├── api/
        └── types/
```

## Configuração

### 1. Variável de ambiente

```bash
cp .env.example .env
# Edite .env e adicione sua ANTHROPIC_API_KEY
```

### 2. Com Docker Compose

```bash
docker-compose up --build
```

Acesse: http://localhost:3000

### 3. Desenvolvimento local

**Backend:**
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # adicione ANTHROPIC_API_KEY
uvicorn main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

Acesse: http://localhost:3000 (proxy para backend em :8000)

## Adicionando Documentos ao RAG

1. **Via API:** `POST /api/documents/upload` (multipart/form-data com campo `file`)
2. **Diretamente:** Coloque arquivos na pasta `backend/docs/` e reinicie o servidor

Formatos suportados: PDF, DOCX, XLSX, XLS, TXT, MD

## Gerenciando Produtos

A API REST em `/api/products` permite CRUD completo de produtos. Use ferramentas como Insomnia ou Postman para gerenciar o catálogo, ou integre com um painel admin.

## Prompt do Bruce Assistente

O Bruce usa o modelo `claude-sonnet-4-6` com um prompt de Sales Enablement configurado para:
- Responder com foco comercial e pré-vendas
- Basear respostas nos documentos indexados (RAG)
- Estruturar respostas sobre produtos: dores → o que entrega → casos de uso → ofertas → diferencial
- Ajudar a contornar objeções comerciais
