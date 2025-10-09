# 🚀 快速部署指南

## 一键部署到Netlify

### Windows用户
```bash
deploy.bat
```

### Mac/Linux用户
```bash
chmod +x deploy.sh
./deploy.sh
```

### 手动部署步骤

1. **推送代码到GitHub**
   ```bash
   git add .
   git commit -m "准备部署"
   git push origin master
   ```

2. **在Netlify中部署**
   - 访问 [netlify.com](https://netlify.com)
   - 点击 "New site from Git"
   - 选择你的GitHub仓库
   - 设置：
     - Build command: (留空)
     - Publish directory: `frontend`
   - 点击 "Deploy site"

3. **配置后端API**
   - 部署后端到 Heroku/Railway/Render
   - 更新前端默认API地址
   - 或让用户在界面上手动配置

## 🔧 后端部署

### Render (推荐)
1. 访问 [render.com](https://render.com)
2. 连接GitHub仓库
3. 创建Web Service:
   - Name: `paper-search-backend`
   - Root Directory: `backend`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. 添加环境变量: `OPENAI_API_KEY`

### Railway
1. 访问 [railway.app](https://railway.app)
2. 连接GitHub仓库
3. 选择 `backend` 文件夹
4. 添加环境变量

### Heroku
```bash
# 安装Heroku CLI后
heroku create your-app-name
heroku config:set OPENAI_API_KEY=your_key
git subtree push --prefix backend heroku main
```

## 📝 重要配置

- **前端**: 自动检测本地/生产环境
- **后端**: 需要设置 `OPENAI_API_KEY`
- **CORS**: 已配置允许所有来源

## 🎯 完成后的URL

- 前端: `https://your-site-name.netlify.app`
- 后端: `https://your-backend-url.herokuapp.com`

## ❓ 需要帮助？

查看 [DEPLOYMENT.md](DEPLOYMENT.md) 获取详细说明。
