(function () {
    const baseUrlInput = document.getElementById('baseUrl');
    const saveBaseUrlBtn = document.getElementById('saveBaseUrl');
    const queryInput = document.getElementById('query');
    const btnSearch = document.getElementById('btnSearch');
    const btnAsk = document.getElementById('btnAsk');
    const resultsUl = document.getElementById('results');
    const answerDiv = document.getElementById('answer');

    // 尝试从环境变量或默认值获取API基址
    const defaultBase = localStorage.getItem('apiBase') ||
        (window.location.hostname === 'localhost' ? 'http://localhost:8000' : 'https://paper-search-backend.onrender.com');
    baseUrlInput.value = defaultBase;

    saveBaseUrlBtn.addEventListener('click', () => {
        localStorage.setItem('apiBase', baseUrlInput.value.trim());
        alert('API 基址已保存');
    });

    function getBase() {
        return baseUrlInput.value.trim().replace(/\/$/, '');
    }

    function renderResults(items) {
        resultsUl.innerHTML = '';
        items.forEach(it => {
            const li = document.createElement('li');
            li.className = 'result-item';
            li.innerHTML = `
				<h3>${it.title}</h3>
				<div class="result-meta">arXiv:${it.arxiv_id} | ${it.published || ''}</div>
				<div class="result-meta">作者: ${(it.authors || []).join(', ')}</div>
				<p>${it.abstract}</p>
				<div>
					<a href="${it.pdf_url}" target="_blank">PDF</a>
					<button data-arxid="${it.arxiv_id}">下载</button>
				</div>
			`;
            li.querySelector('button').addEventListener('click', () => {
                const url = `${getBase()}/api/download?arxiv_id=${encodeURIComponent(it.arxiv_id)}`;
                window.open(url, '_blank');
            });
            resultsUl.appendChild(li);
        });
    }

    btnSearch.addEventListener('click', async () => {
        const q = queryInput.value.trim();
        if (!q) { return; }
        resultsUl.innerHTML = '搜索中...';
        try {
            const res = await fetch(`${getBase()}/api/search?query=${encodeURIComponent(q)}`);
            const data = await res.json();
            renderResults(data.results || []);
        } catch (e) {
            resultsUl.innerHTML = '请求失败';
        }
    });

    btnAsk.addEventListener('click', async () => {
        const q = queryInput.value.trim();
        if (!q) { return; }
        answerDiv.textContent = '生成中...';
        try {
            const res = await fetch(`${getBase()}/api/ask`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query: q })
            });
            const data = await res.json();
            const refs = (data.citations || []).map(c => `[${c.index}] ${c.title} (arXiv:${c.arxiv_id})\n${c.pdf_url}`).join('\n');
            answerDiv.textContent = `${data.answer}\n\n参考文献:\n${refs}`;
        } catch (e) {
            answerDiv.textContent = '请求失败';
        }
    });
})();
