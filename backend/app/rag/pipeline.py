from __future__ import annotations

from dataclasses import dataclass
from typing import List, Dict, Any

import arxiv  # type: ignore
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from langchain_core.language_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate


@dataclass
class ArxivDoc:
	arxiv_id: str
	title: str
	authors: List[str]
	abstract: str
	pdf_url: str
	published: str | None

	@property
	def text(self) -> str:
		return f"Title: {self.title}\nAuthors: {', '.join(self.authors)}\nAbstract: {self.abstract}"

	def to_dict(self) -> Dict[str, Any]:
		return {
			"arxiv_id": self.arxiv_id,
			"title": self.title,
			"authors": self.authors,
			"abstract": self.abstract,
			"pdf_url": self.pdf_url,
			"published": self.published,
		}


class RAGPipeline:
	def __init__(self, chat_model: BaseChatModel):
		self.chat_model = chat_model
		self._vectorizer = TfidfVectorizer(stop_words="english")

	async def _fetch_arxiv(self, query: str, max_results: int = 25) -> List[ArxivDoc]:
		search = arxiv.Search(
			query=query,
			max_results=max_results,
			sort_by=arxiv.SortCriterion.Relevance,
		)
		results: List[ArxivDoc] = []
		for result in search.results():
			results.append(
				ArxivDoc(
					arxiv_id=result.get_short_id(),
					title=result.title or "",
					authors=[a.name for a in (result.authors or [])],
					abstract=result.summary or "",
					pdf_url=(result.pdf_url or f"https://arxiv.org/pdf/{result.get_short_id()}.pdf"),
					published=result.published.strftime("%Y-%m-%d") if result.published else None,
				)
			)
		return results

	async def search_only(self, query: str, k: int = 10) -> List[Dict[str, Any]]:
		arxiv_docs = await self._fetch_arxiv(query=query, max_results=max(25, k))
		if not arxiv_docs:
			return []
		corpus = [d.text for d in arxiv_docs]
		query_vec = self._vectorizer.fit_transform(corpus + [query])
		doc_mat = query_vec[:-1]
		q_vec = query_vec[-1]
		sims = cosine_similarity(doc_mat, q_vec)
		indices = sims.reshape(-1).argsort()[::-1][:k]
		ranked = [arxiv_docs[i].to_dict() for i in indices]
		return ranked

	async def ask(self, query: str, k: int = 5) -> Dict[str, Any]:
		retrieved = await self.search_only(query=query, k=k)
		context_blocks = []
		for i, d in enumerate(retrieved, start=1):
			block = (
				f"[{i}] {d['title']} ({', '.join(d['authors'])})\n"
				f"arXiv:{d['arxiv_id']} | {d['published']}\n"
				f"PDF: {d['pdf_url']}\n"
				f"Abstract: {d['abstract']}\n"
			)
			context_blocks.append(block)
		context_text = "\n\n".join(context_blocks)

		prompt = ChatPromptTemplate.from_messages([
			("system", "You are a helpful research assistant. You must answer using only the provided arXiv context. Always cite sources like [1], [2] inline and include a final References list mapping [i] -> title, arXiv id, and PDF URL."),
			("human", "Query: {query}\n\nContext:\n{context}\n\nAnswer:"),
		])
		chain = prompt | self.chat_model
		response = await chain.ainvoke({"query": query, "context": context_text})
		text = response.content if hasattr(response, "content") else str(response)

		return {
			"query": query,
			"answer": text,
			"citations": [
				{"index": i + 1, "arxiv_id": d["arxiv_id"], "title": d["title"], "pdf_url": d["pdf_url"]}
				for i, d in enumerate(retrieved)
			],
		}
