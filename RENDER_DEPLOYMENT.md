# 🚀 Render部署详细指南

## 为什么选择Render？

✅ **优势**:
- 免费层有750小时/月
- 自动部署和重启
- 简单易用的界面
- 支持Python应用
- 内置环境变量管理
- 自动HTTPS

## 📋 部署步骤

### 1. 准备工作

确保你的代码已经推送到GitHub：
```bash
git add .
git commit -m "准备Render部署"
git push origin master
```

### 2. 注册Render账号

1. 访问 [render.com](https://render.com)
2. 点击 "Get Started for Free"
3. 使用GitHub账号登录

### 3. 创建Web Service

1. **点击 "New" → "Web Service"**
2. **连接GitHub仓库**:
   - 选择你的仓库
   - 点击 "Connect"

3. **配置服务设置**:
   ```
   Name: paper-search-backend
   Environment: Python 3
   Region: Oregon (US West) 或 Singapore (Asia Pacific)
   Branch: master
   Root Directory: backend
   Build Command: pip install -r requirements.txt
   Start Command: uvicorn app.main:app --host 0.0.0.0 --port $PORT
   ```

### 4. 配置环境变量

在 "Environment Variables" 部分添加：

| Key | Value | 说明 |
|-----|-------|------|
| `OPENAI_API_KEY` | 你的OpenAI API密钥 | 必需 |
| `LLM_PROVIDER` | `openai` | 可选，默认值 |
| `OPENAI_MODEL` | `gpt-4o-mini` | 可选，默认值 |
| `LLM_TEMPERATURE` | `0.1` | 可选，默认值 |

### 5. 部署

1. 点击 "Create Web Service"
2. Render会自动开始构建
3. 等待部署完成（通常需要2-5分钟）

### 6. 获取服务URL

部署完成后，你会看到：
- **服务URL**: `https://paper-search-backend-xxx.onrender.com`
- **状态**: Live

## 🔧 配置前端

### 更新默认API地址

在 `frontend/app.js` 中，将默认API地址更新为你的Render服务URL：

```javascript
const defaultBase = localStorage.getItem('apiBase') || 
    (window.location.hostname === 'localhost' ? 
        'http://localhost:8000' : 
        'https://paper-search-backend-xxx.onrender.com');
```

### 重新部署前端

1. 更新代码后推送到GitHub
2. Netlify会自动重新部署

## 🧪 测试部署

### 1. 测试后端API

```bash
# 健康检查
curl https://paper-search-backend-xxx.onrender.com/api/health

# 搜索测试
curl "https://paper-search-backend-xxx.onrender.com/api/search?query=machine%20learning"
```

### 2. 测试前端

1. 访问你的Netlify网站
2. 在API配置中输入Render服务URL
3. 测试搜索和问答功能

## ⚠️ 注意事项

### Render免费层限制

1. **睡眠机制**: 15分钟无请求后服务会睡眠
2. **冷启动**: 睡眠后首次请求需要30-60秒启动
3. **月限制**: 750小时/月

### 优化建议

1. **使用Uptime监控**: 定期ping服务防止睡眠
2. **考虑付费计划**: 如果需要24/7运行
3. **缓存策略**: 实现适当的缓存减少API调用

## 🔍 故障排除

### 常见问题

1. **构建失败**
   - 检查 `requirements.txt` 是否完整
   - 确保Python版本兼容

2. **启动失败**
   - 检查启动命令是否正确
   - 查看构建日志

3. **API调用失败**
   - 检查CORS设置
   - 验证环境变量

4. **服务睡眠**
   - 这是免费层的正常行为
   - 首次请求会较慢

### 查看日志

1. 在Render Dashboard中点击你的服务
2. 查看 "Logs" 标签页
3. 分析错误信息

## 📊 监控和维护

### 1. 服务状态监控

- 定期检查服务状态
- 设置告警通知

### 2. 性能优化

- 监控响应时间
- 优化数据库查询
- 实现缓存机制

### 3. 安全更新

- 定期更新依赖包
- 监控安全漏洞

## 🎉 完成！

部署完成后，你的论文搜索引擎就完全上线了：

- **前端**: `https://your-site.netlify.app`
- **后端**: `https://paper-search-backend-xxx.onrender.com`

用户可以通过前端界面搜索论文，后端会处理搜索和问答请求！
