# Enterprise Multi-Source RAG

Tech stack
- Python FastAPI backend
- Angular frontend
- FAISS vector database
- HuggingFace embeddings
- Multi-source ingestion (PDF, CSV, Website)
- Re-ranking
- Deployable to AWS/Azure

Run backend:
cd backend
pip install -r requirements.txt
uvicorn app:app --reload

Run frontend:
cd frontend/angular-rag-app
npm install
ng serve
