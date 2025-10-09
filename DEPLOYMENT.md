# 论文搜索引擎部署指南

## 前端部署到Netlify

### 方法一：通过Git部署（推荐）

1. **推送代码到GitHub**
   ```bash
   git add .
   git commit -m "准备部署到Netlify"
   git push origin master
   ```

2. **在Netlify中连接GitHub仓库**
   - 访问 [netlify.com](https://netlify.com)
   - 点击 "New site from Git"
   - 选择 GitHub 并授权
   - 选择你的仓库
   - 部署设置：
     - Build command: 留空（因为前端是静态文件）
     - Publish directory: `frontend`
     - 点击 "Deploy site"

3. **配置环境变量（可选）**
   - 在Netlify Dashboard中，进入 Site settings > Environment variables
   - 添加 `REACT_APP_API_URL` 或类似变量来设置默认API地址

### 方法二：手动上传

1. **准备前端文件**
   - 确保 `frontend` 文件夹包含所有必要文件
   - 检查 `netlify.toml` 配置

2. **上传到Netlify**
   - 访问 [netlify.com](https://netlify.com)
   - 点击 "Add new site" > "Deploy manually"
   - 将 `frontend` 文件夹拖拽到部署区域

## 后端部署建议

### ⚠️ 重要：后端不能部署到Netlify
Netlify只支持静态网站，不支持Python FastAPI后端。请使用以下平台：

### 选项1：Render（推荐）

1. **访问Render并注册**
   - 访问 [render.com](https://render.com)
   - 使用GitHub账号注册/登录

2. **创建新的Web Service**
   - 点击 "New" → "Web Service"
   - 连接你的GitHub仓库
   - 选择仓库并配置：
     - **Name**: `paper-search-backend`
     - **Environment**: `Python 3`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
     - **Root Directory**: `backend`

3. **配置环境变量**
   - 在Environment Variables部分添加：
     - `OPENAI_API_KEY`: 你的OpenAI API密钥
     - `LLM_PROVIDER`: `openai`
     - `OPENAI_MODEL`: `gpt-4o-mini` (可选)

4. **部署**
   - 点击 "Create Web Service"
   - Render会自动开始构建和部署
   - 等待部署完成，获取服务URL

5. **获取后端URL**
   - 部署完成后，在Dashboard中可以看到服务URL
   - 格式类似：`https://paper-search-backend-xxx.onrender.com`

### 选项2：Railway

1. **连接GitHub仓库**
   - 访问 [railway.app](https://railway.app)
   - 连接你的GitHub仓库
   - 选择 `backend` 文件夹作为根目录

2. **配置环境变量**
   - 在Railway Dashboard中添加 `OPENAI_API_KEY`

### 选项3：Heroku

1. **安装Heroku CLI并登录**
   ```bash
   heroku login
   heroku create your-paper-search-backend
   ```

2. **配置环境变量**
   ```bash
   heroku config:set OPENAI_API_KEY=your_openai_key
   heroku config:set LLM_PROVIDER=openai
   ```

3. **部署**
   ```bash
   git subtree push --prefix backend heroku main
   ```

## 配置说明

### 前端配置
- 默认API地址会根据域名自动调整
- 用户可以在界面上手动修改API地址
- 支持本地开发和生产环境

### 后端配置
- 需要设置 `OPENAI_API_KEY` 环境变量
- 确保CORS设置允许前端域名访问
- 建议使用HTTPS

## 域名配置

1. **自定义域名**
   - 在Netlify Dashboard中添加自定义域名
   - 配置DNS记录

2. **更新API地址**
   - 部署后端后，更新前端的默认API地址
   - 或者让用户手动配置

## 故障排除

### 常见问题

1. **CORS错误**
   - 检查后端CORS设置
   - 确保允许前端域名

2. **API连接失败**
   - 检查后端是否正常运行
   - 验证API地址配置

3. **环境变量问题**
   - 确保后端环境变量正确设置
   - 检查API密钥是否有效

### 调试步骤

1. 检查浏览器控制台错误
2. 验证API端点是否可访问
3. 检查网络请求状态
4. 查看后端日志

## 性能优化

1. **前端优化**
   - 启用Gzip压缩
   - 设置适当的缓存头
   - 使用CDN

2. **后端优化**
   - 使用生产级WSGI服务器
   - 配置适当的超时设置
   - 启用日志记录
