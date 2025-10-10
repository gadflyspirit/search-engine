import os
from langchain_core.language_models import BaseChatModel
from langchain_openai import ChatOpenAI

try:
	from langchain_community.chat_models import ChatTongyi  # type: ignore
except Exception:  # pragma: no cover
	ChatTongyi = None  # type: ignore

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

	if provider in ("qwen", "tongyi", "bailian"):
		if ChatTongyi is None:
			raise RuntimeError("ChatTongyi not available; please install 'langchain-community' and 'dashscope'")
		qwen_model = os.getenv("QWEN_MODEL", "qwen-turbo")
		# 支持百炼控制台命名的密钥环境变量；与 DashScope API Key 等价
		api_key = os.getenv("DASHSCOPE_API_KEY") or os.getenv("BAILIAN_API_KEY")
		if not api_key:
			raise RuntimeError("DASHSCOPE_API_KEY or BAILIAN_API_KEY not set")
		return ChatTongyi(model=qwen_model, api_key=api_key, temperature=temperature)

	if ChatOllama is None:
		raise RuntimeError("ChatOllama not available; set LLM_PROVIDER=openai instead")
	ollama_model = os.getenv("OLLAMA_MODEL", "qwen2:7b-instruct")
	return ChatOllama(model=ollama_model, temperature=temperature)
