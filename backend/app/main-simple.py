from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Paper Search Engine", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Paper Search Engine API"}

@app.get("/api/health")
async def health():
    return {"status": "ok"}

@app.get("/api/search")
async def search(query: str = "test"):
    return {
        "query": query,
        "results": [
            {
                "arxiv_id": "test-001",
                "title": "Test Paper",
                "authors": ["Test Author"],
                "abstract": "This is a test paper",
                "pdf_url": "https://example.com/test.pdf",
                "published": "2024-01-01"
            }
        ]
    }

@app.post("/api/ask")
async def ask(body: dict):
    return {
        "query": body.get("query", "test"),
        "answer": "This is a test answer",
        "citations": []
    }
