from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import os

from ingest import ingest_pdf, ingest_csv, ingest_website
from retriever import vector_search, rerank
from graph_module import graph_query

app = FastAPI()

# ------------- CORS FIX -------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200",
        "*"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ------------------------------------


os.makedirs("data/pdfs", exist_ok=True)
os.makedirs("data/csv", exist_ok=True)


@app.get("/")
def root():
    return {"message": "Backend OK"}


@app.post("/ingest/pdf")
async def ingest_pdf_api(file: UploadFile = File(...)):
    path = f"data/pdfs/{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())
    ingest_pdf(path)
    return {"message": "PDF ingested"}


@app.post("/ingest/csv")
async def ingest_csv_api(file: UploadFile = File(...)):
    path = f"data/csv/{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())
    ingest_csv(path)
    return {"message": "CSV ingested"}


@app.post("/ingest/website")
async def ingest_site_api(url: str = Form(...)):
    ingest_website(url)
    return {"message": "Website ingested"}


@app.post("/query")
async def query_api(q: str = Form(...)):
    docs = vector_search(q)
    ranked = rerank(q, docs)
    graph = graph_query(q)

    return {
        "answer": ranked[0] if ranked else "No answer found",
        "sources": ranked,
        "graph": graph
    }
