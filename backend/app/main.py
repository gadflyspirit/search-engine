from fastapi import FastAPI, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import io
import httpx

from .rag.pipeline import RAGPipeline
from .llm.provider import build_chat_model


class AskRequest(BaseModel):
	query: str
	k: int | None = 5


def create_app() -> FastAPI:
	app = FastAPI(title="Paper Search Engine", version="0.1.0")

	app.add_middleware(
		CORSMiddleware,
		allow_origins=["*"],
		allow_credentials=True,
		allow_methods=["*"],
		allow_headers=["*"],
	)

	chat_model = build_chat_model()
	rag = RAGPipeline(chat_model=chat_model)

	@app.get("/api/health")
	async def health():
		return {"status": "ok"}

	@app.get("/api/search")
	async def search(query: str = Query(..., min_length=2), k: int = 10):
		results = await rag.search_only(query=query, k=k)
		return {"query": query, "results": results}

	@app.post("/api/ask")
	async def ask(body: AskRequest):
		answer = await rag.ask(query=body.query, k=body.k or 5)
		return answer

	@app.get("/api/download")
	async def download(arxiv_id: str | None = None, pdf_url: str | None = None):
		if not arxiv_id and not pdf_url:
			raise HTTPException(status_code=400, detail="arxiv_id or pdf_url is required")
		url = pdf_url or f"https://arxiv.org/pdf/{arxiv_id}.pdf"
		headers = {
			"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
			"Accept": "application/pdf,application/octet-stream;q=0.9,*/*;q=0.8",
			"Referer": "https://arxiv.org/",
		}
		async with httpx.AsyncClient(timeout=90, follow_redirects=True, headers=headers) as client:
			resp = await client.get(url)
			if resp.status_code != 200 or not resp.content:
				raise HTTPException(status_code=resp.status_code, detail="Failed to fetch PDF")
			filename_base = (arxiv_id or "paper").replace("/", "_")
			filename = filename_base + ".pdf"
			return StreamingResponse(
				io.BytesIO(resp.content),
				media_type="application/pdf",
				headers={"Content-Disposition": f"attachment; filename=\"{filename}\""},
			)

	return app


app = create_app()
