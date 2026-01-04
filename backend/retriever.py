import pickle
from sentence_transformers import SentenceTransformer, CrossEncoder
from sklearn.neighbors import NearestNeighbors

TEXT_FILE = "store.txt"
INDEX_FILE = "nn.index"

EMBED_MODEL = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
RERANK_MODEL = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def load_corpus():
    with open(TEXT_FILE, "r", encoding="utf-8") as f:
        return [l.strip() for l in f.readlines()]


def load_index():
    with open(INDEX_FILE, "rb") as f:
        return pickle.load(f)


def vector_search(query, k=6):
    corpus = load_corpus()
    model: NearestNeighbors = load_index()

    q_emb = EMBED_MODEL.encode([query])

    distances, indices = model.kneighbors(q_emb, n_neighbors=k)

    return [corpus[i] for i in indices[0]]


def rerank(query, docs):
    pairs = [(query, d) for d in docs]
    scores = RERANK_MODEL.predict(pairs)

    sorted_docs = [d for _, d in sorted(zip(scores, docs), reverse=True)]
    return sorted_docs[:3]
