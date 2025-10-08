import os
from langchain_core.language_models import BaseChatModel
from langchain_openai import ChatOpenAI

try:
	from langchain_community.chat_models import ChatOllama  # type: ignore
except Exception:  # pragma: no cover
	ChatOllama = None  # type: ignore


def build_chat_model() -> BaseChatModel:
	provider = os.getenv("LLM_PROVIDER", "ollama").lower()
	temperature = float(os.getenv("LLM_TEMPERATURE", "0.1"))

	if provider == "openai":
		model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
		base_url = os.getenv("OPENAI_BASE_URL") or None
		api_key = os.getenv("OPENAI_API_KEY", "not-needed-if-local")
		return ChatOpenAI(model=model, base_url=base_url, api_key=api_key, temperature=temperature)

	if ChatOllama is None:
		raise RuntimeError("ChatOllama not available; set LLM_PROVIDER=openai instead")
	ollama_model = os.getenv("OLLAMA_MODEL", "qwen2:7b-instruct")
	return ChatOllama(model=ollama_model, temperature=temperature)
