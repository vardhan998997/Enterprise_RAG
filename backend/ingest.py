import os
import pickle
import pandas as pd
import numpy as np
import requests
from bs4 import BeautifulSoup
from PyPDF2 import PdfReader
from sklearn.neighbors import NearestNeighbors
from sentence_transformers import SentenceTransformer

# storage files
INDEX_FILE = "nn.index"
TEXT_FILE = "store.txt"

# embedding model
EMBED_MODEL = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def load_text_store():
    if not os.path.exists(TEXT_FILE):
        return []
    with open(TEXT_FILE, "r", encoding="utf-8") as f:
        return [line.strip() for line in f.readlines()]


def save_text_store(texts):
    with open(TEXT_FILE, "a", encoding="utf-8") as f:
        for t in texts:
            f.write(t.strip().replace("\n", " ") + "\n")


def load_index():
    if os.path.exists(INDEX_FILE):
        with open(INDEX_FILE, "rb") as f:
            return pickle.load(f)
    return None


def save_index(model):
    with open(INDEX_FILE, "wb") as f:
        pickle.dump(model, f)


def rebuild_index():
    texts = load_text_store()
    if not texts:
        return

    vectors = EMBED_MODEL.encode(texts)

    model = NearestNeighbors(n_neighbors=5, metric="cosine")
    model.fit(vectors)

    save_index(model)


def chunk_text(text: str):
    text = text.replace("\n", " ")
    chunks = text.split(". ")
    return [c.strip() for c in chunks if len(c.strip()) > 20]


def ingest_pdf(path):
    reader = PdfReader(path)
    full_text = ""

    for page in reader.pages:
        if page.extract_text():
            full_text += page.extract_text()

    chunks = chunk_text(full_text)

    save_text_store(chunks)
    rebuild_index()


def ingest_csv(path):
    df = pd.read_csv(path)
    rows = df.astype(str).apply(lambda r: " ".join(r.values), axis=1).tolist()

    save_text_store(rows)
    rebuild_index()


def ingest_website(url):
    html = requests.get(url, timeout=10).text
    soup = BeautifulSoup(html, "html.parser")

    text = soup.get_text(separator=" ")
    chunks = chunk_text(text)

    save_text_store(chunks)
    rebuild_index()
