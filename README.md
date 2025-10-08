# 论文搜索引擎 (arXiv + RAG + Qwen)

本项目实现：
- 本地可离线运行的 LLM（Ollama + Qwen2 指令版），LangChain 0.3 编排。
- 以 arXiv 为知识源的 RAG 流水线，返回可追溯引用。
- FastAPI 后端提供 /api/search、/api/ask、/api/download。
- 纯前端静态站点（Netlify 可部署）。线上版需改用 OpenAI 兼容推理 API。

## 目录结构

```
backend/
  app/
    __init__.py
    main.py
    llm/provider.py
    rag/pipeline.py
frontend/
  index.html
  style.css
  app.js
requirements.txt
netlify.toml
```

## 环境准备

- Python 3.10+
- 可选（本地离线）：[Ollama](https://ollama.com) 并拉取 Qwen 模型
  - Windows 安装 Ollama 后运行：
    ```bash
    ollama pull qwen2:7b-instruct
    ollama serve
    ```
- 线上部署：准备一个 OpenAI 兼容的 API（如官方 OpenAI / 自建 vLLM / 云端 Ollama 的 openai 代理）。

## 安装依赖

```bash
pip install -r requirements.txt
```

## 本地运行（离线 Qwen）

1. 启动 Ollama：`ollama serve`
2. 环境变量（PowerShell 示例）：
   ```powershell
   $env:LLM_PROVIDER = "ollama"
   $env:OLLAMA_MODEL = "qwen2:7b-instruct"
   ```
3. 启动后端：
   ```bash
   uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
   ```
4. 前端：直接打开 `frontend/index.html`（或使用任意静态服务器）。默认指向 `http://localhost:8000`。

## 线上部署（Netlify）

1. 后端：部署在任意云端（如 Render、Railway、自建服务器）。并提供 OpenAI 兼容 API：
   - 设置：
     - `LLM_PROVIDER=openai`
     - `OPENAI_BASE_URL`（可选，官方 OpenAI 则不需要）
     - `OPENAI_MODEL`
     - `OPENAI_API_KEY`
2. 前端：将 `frontend/` 目录连接到 Netlify 仓库，`netlify.toml` 已配置发布目录。
3. 在网站打开后，在页面顶部“后端 API 基址”填写你的后端地址并保存，例如：`https://your-backend.example.com`。

## API 说明

- GET `/api/search?query=...&k=10`：返回 arXiv 检索和排序后的文献元数据。
- POST `/api/ask` `{ "query": "...", "k": 5 }`：RAG 生成回答，包含 `citations` 列表（可追溯引用）。
- GET `/api/download?arxiv_id=XXXX.XXXXX` 或 `?pdf_url=...`：下载 PDF。

## 设计细节

- 检索：调用 `arxiv` 库获取候选文献，使用 TF‑IDF + 余弦相似度进行轻量排序（无需外部向量数据库）。
- 生成：LangChain 0.3 的 `ChatPromptTemplate` + 可切换的聊天模型（本地 Ollama Qwen / OpenAI 兼容）。
- 引用：在提示中强制 [i] 形式的内联引用，并在响应中回传 `citations` 以便前端渲染参考文献。

## 常见问题

- Windows 下端口被占用：将前端“后端 API 基址”改为可用的后端地址，或修改 `uvicorn` 端口。
- Ollama 未安装或未运行：请先安装并 `ollama serve`，或切换到 `LLM_PROVIDER=openai` 模式。
- arXiv 访问网络：本地必须联网以搜索和下载论文；模型推理可离线（在 Ollama 已拉取模型情况下）。

## 许可证
MIT
