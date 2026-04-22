# Brick World LEGO Recommendation Chatbot

Brick World LEGO Recommendation Chatbot is a full-stack prototype for a LEGO store assistant. The application lets users describe what kind of LEGO set they want in natural language and returns a curated top-10 recommendation list with product images, prices, age range, pieces, recommendation reasons, and a WhatsApp call-to-action.

The most important part of the project is the textual recommendation engine. It combines intent parsing, structured catalog filters, lexical retrieval, dense semantic embeddings, reranking, diversification, and response formatting into a single chatbot flow that can be consumed by a FastAPI backend and a React frontend.

## What The Solution Provides

This project solves a practical retail discovery problem: users often do not know the exact LEGO set name or category they want. Instead of browsing a large catalog manually, they can ask for natural needs such as:

- `cheap star wars set`
- `flowers for decoration`
- `lego for small kid`
- `big technic car`
- `architecture landmark for adults`

The system interprets the query, searches the catalog, ranks candidate products, and presents a visually rich selection. It is designed as a demo-ready assistant for an academic or professional presentation, not as a generic ecommerce grid.

The current solution includes:

- Public chatbot UI with a modern assistant-style interface.
- Top-10 LEGO recommendations from the product catalog.
- Hybrid retrieval using TF-IDF and Sentence Transformer embeddings.
- SQLite-backed catalog so admin-created products can be used by the chatbot.
- Admin CRUD panel for products.
- Admin authentication with httpOnly cookie sessions.
- Manual reindexing and automatic reindexing after product writes.
- Local-only visual chat history in the browser.
- WhatsApp CTA per recommended product.
- Docker Compose orchestration for backend and frontend.

## Core Chatbot Pipeline

The recommendation flow is:

```text
user query
-> query_parser
-> text_retrieval
-> quality_reranking
-> product_type_reranking
-> diversification
-> chatbot_formatter
-> FastAPI API
-> React frontend
```

### 1. Query Parsing

`engine/query_parser.py` normalizes the user query and extracts rule-based intent signals. It detects useful structured constraints such as:

- theme or franchise hints
- age group intent
- budget or price constraints
- size and piece-count hints
- difficulty hints
- product-type hints
- display/decor/collector intent

The parser also builds a clean retrieval query, which helps the retrieval engine search with less noise.

### 2. Retrieval

`engine/text_retrieval.py` supports three retrieval modes:

- `tfidf`: lexical baseline with TF-IDF.
- `semantic_dense`: dense embedding retrieval with Sentence Transformers.
- `hybrid`: default mode, combining lexical, dense semantic, and metadata signals.

The default mode is `hybrid`.

The hybrid score is explicit and inspectable:

```text
final_score =
  0.30 * tfidf_score
+ 0.55 * dense_score
+ 0.15 * metadata_bonus
```

Dense embeddings are generated with:

```python
SentenceTransformer("all-MiniLM-L6-v2")
```

The semantic layer is implemented in `engine/semantic_embeddings.py`. It builds enriched product documents using fields such as:

- name
- theme
- subtheme
- theme group
- category
- description
- difficulty
- age group
- pieces and minifigs when useful

Embeddings are cached in memory and are not recomputed on every request.

### 3. Display / Decor / Collector Boost

The engine includes a small explainable adjustment for queries like:

- `display set for collectors`
- `architecture landmark for adults`
- `flowers for decoration`

It does not introduce a new model. It adds catalog-derived semantic tags and a capped metadata bonus when existing catalog fields support display, adult, collectible, architecture, art, botanical, or decorative intent.

### 4. Reranking

After retrieval, the system applies:

- `quality_reranking`: improves ranking using catalog metadata quality signals.
- `product_type_reranking`: aligns product types with query intent.
- `diversification`: avoids returning a visually repetitive top 10.

These steps sit on top of retrieval and are kept modular.

### 5. Formatting

`engine/chatbot_formatter.py` turns raw recommendations into chatbot-friendly output:

- summary
- applied filter text
- item text
- product metadata
- image URL
- scores for debugging

The frontend currently hides some technical filter copy to keep the UI clean, but the backend still returns metadata for inspection.

## Application Architecture

```text
lego-store/
|-- backend/
|   |-- main.py                # FastAPI app and public chatbot endpoint
|   |-- admin_routes.py        # Admin auth, CRUD, reindex endpoints
|   |-- admin_auth.py          # Cookie session auth and password hashing
|   |-- init_db.py             # CSV -> SQLite migration script
|   `-- requirements.txt
|-- engine/
|   |-- query_parser.py
|   |-- text_retrieval.py
|   |-- semantic_embeddings.py
|   |-- recommendation_service.py
|   |-- chatbot_formatter.py
|   |-- catalog_repository.py
|   |-- runtime_state.py
|   |-- quality_reranking.py
|   |-- product_type_reranking.py
|   `-- diversification.py
|-- frontend/
|   |-- src/
|   |   |-- components/
|   |   |-- pages/
|   |   |-- services/
|   |   `-- styles/
|   |-- public/branding/
|   `-- package.json
|-- data/
|   `-- products.csv
|-- evaluation/
|   |-- evaluate_recommender.py
|   `-- compare_retrieval_modes.py
|-- docker-compose.yml
`-- README.md
```

## Backend

The backend is a FastAPI application in `backend/main.py`.

### Public Endpoints

```http
GET /health
POST /chat/recommend
```

Example request:

```bash
curl -X POST http://localhost:8000/chat/recommend \
  -H "Content-Type: application/json" \
  -d '{"query":"flowers for decoration","top_k":10}'
```

Example response shape:

```json
{
  "user_query": "flowers for decoration",
  "top_k": 10,
  "summary": "...",
  "applied_filters_text": "...",
  "items": [
    {
      "set_id": "10280-1",
      "name": "Flower Bouquet",
      "theme": "Icons",
      "subtheme": "Botanical Collection",
      "us_retail_price": 59.99,
      "agerange_min": 18,
      "pieces": 756,
      "score": 0.6422,
      "tfidf_score": 0.5403,
      "dense_score": 0.6747,
      "metadata_bonus": 0.7267,
      "image_url": "...",
      "text": "..."
    }
  ],
  "metadata": {
    "retrieval_mode": "hybrid",
    "tfidf_weight": 0.3,
    "dense_weight": 0.55,
    "metadata_weight": 0.15,
    "embeddings_used": true
  }
}
```

## Catalog Persistence

The original product catalog is stored in:

```text
data/products.csv
```

The live catalog is stored in SQLite. This is important because the admin panel can add, edit, activate, and deactivate products without treating the CSV as the live source.

The database table is `products` and includes fields such as:

- `set_id`
- `name`
- `year`
- `theme`
- `subtheme`
- `theme_group`
- `category`
- `pieces`
- `minifigs`
- `agerange_min`
- `age_group_label`
- `us_retail_price`
- `image_url`
- `difficulty`
- `stock`
- `available`
- `description`
- `is_active`
- `created_at`
- `updated_at`

`engine/catalog_repository.py` hides SQLite details from the recommendation engine and returns catalog data as DataFrames or dictionaries.

## Reindexing

The engine uses in-memory caches for:

- TF-IDF vectorizer and matrix
- dense product embeddings
- retrieval engine instances

`engine/runtime_state.py` exposes:

```python
refresh_engine_index()
```

This reloads active products from SQLite and rebuilds retrieval indexes. Admin writes reindex automatically by default, and the admin UI also provides a manual `Reindex catalog` action.

## Admin API

Admin endpoints are protected by a simple real authentication layer:

- one admin user
- credentials from environment variables
- PBKDF2 password hash
- signed session token
- httpOnly cookie
- no OAuth
- no user database

### Auth Endpoints

```http
POST /admin/auth/login
GET /admin/auth/me
POST /admin/auth/logout
```

### Product Admin Endpoints

```http
GET /admin/products
GET /admin/products/options
GET /admin/products/{set_id}
POST /admin/products
PUT /admin/products/{set_id}
PATCH /admin/products/{set_id}/status
POST /admin/reindex
```

The admin UI consumes these endpoints from `/admin`.

## Frontend

The frontend is a React + Vite app.

Main features:

- Assistant-style public chatbot UI.
- Sidebar with local-only chat history.
- Large visual recommendation cards.
- Product images, theme, subtheme, price, age, pieces, and reason.
- WhatsApp CTA per result.
- Store logo watermark in the chat background.
- Admin UI at `/admin`.

The chat history is intentionally local-only:

- stored in `localStorage`
- survives refresh
- never sent to the backend
- does not affect future recommendations
- does not provide conversational memory

This keeps the recommendation engine stateless and easier to evaluate.

## Admin UI

The admin panel is available at:

```text
http://localhost:5173/admin
```

It supports:

- login/logout
- product listing
- search by name or `set_id`
- filters by theme, category, and active status
- create product
- edit product
- activate/deactivate product
- manual catalog reindex
- quick product templates for demo data entry

The product form is organized into friendly sections instead of a long technical list of fields.

## Tech Stack

### Frontend

- React 18
- Vite 6
- CSS
- localStorage for visual chat history

### Backend

- Python 3.12
- FastAPI
- Uvicorn
- Pydantic

### Recommendation Engine

- pandas
- scikit-learn
- scipy
- sentence-transformers
- PyTorch
- `all-MiniLM-L6-v2`

### Persistence

- SQLite
- CSV used only as initial seed source

### Infrastructure

- Docker
- Docker Compose

## Environment Variables

Root `.env.example`:

```env
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD_HASH=pbkdf2_sha256$260000$...
ADMIN_SESSION_SECRET=change-this-to-a-long-random-secret
ADMIN_COOKIE_SECURE=false
```

Frontend `.env.example`:

```env
VITE_API_BASE_URL=http://localhost:8000
VITE_BACKEND_INTERNAL_URL=http://localhost:8000
```

For Docker Compose, the frontend uses:

```env
VITE_API_BASE_URL=/api
VITE_BACKEND_INTERNAL_URL=http://backend:8000
```

The Vite dev server proxies `/api` to the backend container.

## Generate An Admin Password Hash

Use:

```bash
python -m backend.admin_auth --hash-password "your-password"
```

Then place the result in:

```env
ADMIN_PASSWORD_HASH=...
```

The Docker Compose file includes demo defaults:

```text
Email: admin@example.com
Password: admin123
```

Change these values before exposing the app outside local development.

## Run With Docker Compose

From the repository root:

```bash
docker compose up --build
```

Then open:

```text
Frontend: http://localhost:5173
Backend:  http://localhost:8000
Admin:    http://localhost:5173/admin
```

Health check:

```bash
curl http://localhost:8000/health
```

The first backend startup can take longer because the Sentence Transformer model and retrieval indexes are warmed.

## Run Locally Without Docker

### 1. Backend

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
```

Initialize SQLite from the CSV:

```bash
python -m backend.init_db
```

Run FastAPI:

```bash
uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

### 2. Frontend

In another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```

## Database Initialization

The database can be initialized manually with:

```bash
python -m backend.init_db
```

Useful options:

```bash
python -m backend.init_db --replace
python -m backend.init_db --db backend/storage/lego_catalog.db --csv data/products.csv
```

`--replace` updates existing rows from the CSV. Without it, the script inserts only missing `set_id` values.

## Evaluation

Evaluation scripts live in `evaluation/`.

Run baseline/manual evaluation:

```bash
python evaluation/evaluate_recommender.py --retrieval-mode current
```

Run hybrid evaluation:

```bash
python evaluation/evaluate_recommender.py --retrieval-mode hybrid --output-prefix manual_eval_hybrid
```

Compare modes:

```bash
python evaluation/compare_retrieval_modes.py --top-k 10
```

Outputs are written to:

```text
archive/evaluation/
```

The comparison supports:

- `tfidf`
- `hybrid`
- `semantic_dense`
- manual labels
- proxy relevance
- top-1 useful
- top-3 useful
- top-10 acceptable
- average relevance
- top-10 variety
- hybrid weight tuning

## Important Design Decisions

### Why Hybrid Retrieval?

TF-IDF is strong when the user mentions exact catalog words, but weak for natural concept-based queries. Dense embeddings are better for semantic similarity, but can overgeneralize. The hybrid approach keeps lexical precision and adds semantic flexibility.

### Why SQLite?

SQLite is enough for this MVP/admin phase:

- simple to run
- easy Docker volume persistence
- no external database service
- enough for a demo catalog

The repository layer keeps the rest of the engine independent from SQLite details.

### Why No Conversational Memory?

The chatbot is intentionally stateless from the backend perspective. Local history is only a visual convenience in the browser. This makes the recommender easier to test, compare, and explain.

### Why Reindex After Admin Writes?

The engine uses in-memory retrieval structures. After products change, the indexes must be refreshed so the chatbot uses the updated SQLite catalog. For this prototype, a full rebuild is simple and defensible.

## Security Notes

The admin authentication is suitable for a local MVP/demo but should be hardened before production:

- set a strong `ADMIN_SESSION_SECRET`
- replace demo credentials
- set `ADMIN_COOKIE_SECURE=true` behind HTTPS
- restrict CORS and deployment origins
- consider rate limiting login attempts
- consider a real user model if multiple admins are needed

## Current Limitations

- No image-based recommendation mode yet.
- No multi-user admin accounts.
- No production-grade authorization roles.
- No incremental embedding updates.
- No external inventory/payment integration.
- Local chat history is browser-only.

## Useful Commands

Build frontend:

```bash
cd frontend
npm run build
```

Compile backend and engine:

```bash
python -m compileall backend engine
```

Run a recommendation from the CLI:

```bash
python -m engine.recommendation_service --query "flowers for decoration" --top-k 10 --retrieval-mode hybrid
```

Rebuild Docker services:

```bash
docker compose up -d --build backend frontend
```

Stop services:

```bash
docker compose down
```

Reset the Docker SQLite volume:

```bash
docker compose down -v
```

Then rebuild:

```bash
docker compose up --build
```
