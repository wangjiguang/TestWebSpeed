# 网速测试工具部署文档

本文档描述了如何部署网速测试工具的前端和后端组件。

## 系统要求

### 硬件要求

- **CPU**: 至少2核
- **内存**: 至少2GB RAM
- **存储**: 至少1GB可用空间
- **网络**: 高速互联网连接（建议100Mbps以上）

### 软件要求

- **操作系统**: Linux (推荐Ubuntu 20.04+)、Windows Server 2016+或macOS
- **Node.js**: v16.0.0或更高版本
- **Python**: 3.8或更高版本
- **Web服务器**: Nginx或Apache (可选，用于生产环境)

## 部署步骤

### 1. 准备环境

#### 安装Node.js

```bash
# 使用nvm安装Node.js (推荐)
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
source ~/.bashrc
nvm install 16
nvm use 16

# 验证安装
node -v
npm -v
```

#### 安装Python和依赖

```bash
# 安装Python 3.8+
sudo apt update
sudo apt install python3 python3-pip python3-venv

# 验证安装
python3 --version
pip3 --version
```

### 2. 部署后端

#### 克隆代码库

```bash
git clone https://your-repository-url.git
cd speedtest
```

#### 创建Python虚拟环境

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # 在Windows上使用: venv\Scripts\activate
```

#### 安装后端依赖

```bash
pip install -r requirements.txt
```

#### 配置环境变量

创建`.env`文件：

```bash
touch .env
```

编辑`.env`文件，添加以下内容：

```
SERVER_HOST=0.0.0.0
SERVER_PORT=5000
LOG_LEVEL=INFO
LOG_FILE=speedtest.log
```

#### 启动后端服务

开发环境：

```bash
python app.py
```

生产环境（使用Gunicorn）：

```bash
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker app:app -b 0.0.0.0:5000
```

### 3. 部署前端

#### 安装前端依赖

```bash
cd ../frontend
npm install
```

#### 构建前端

```bash
npm run build
```

这将在`dist`目录中生成静态文件。

#### 配置前端API地址

在生产环境中，您需要配置前端应用连接到正确的API地址。

编辑`.env.production`文件：

```
VITE_API_BASE_URL=http://your-server-address:5000/api
```

然后重新构建前端：

```bash
npm run build
```

### 4. 使用Web服务器部署（生产环境）

#### 使用Nginx

安装Nginx：

```bash
sudo apt install nginx
```

配置Nginx：

```bash
sudo nano /etc/nginx/sites-available/speedtest
```

添加以下配置：

```nginx
server {
    listen 80;
    server_name your-domain.com;

    # 前端静态文件
    location / {
        root /path/to/speedtest/frontend/dist;
        index index.html;
        try_files $uri $uri/ /index.html;
    }

    # 后端API代理
    location /api {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

启用配置并重启Nginx：

```bash
sudo ln -s /etc/nginx/sites-available/speedtest /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 5. 设置系统服务（可选）

为后端创建系统服务，以便自动启动：

```bash
sudo nano /etc/systemd/system/speedtest.service
```

添加以下内容：

```
[Unit]
Description=Speed Test API Service
After=network.target

[Service]
User=your-username
WorkingDirectory=/path/to/speedtest/backend
ExecStart=/path/to/speedtest/backend/venv/bin/gunicorn -w 4 -k uvicorn.workers.UvicornWorker app:app -b 0.0.0.0:5000
Restart=always
RestartSec=5
Environment="PATH=/path/to/speedtest/backend/venv/bin"

[Install]
WantedBy=multi-user.target
```

启用并启动服务：

```bash
sudo systemctl enable speedtest
sudo systemctl start speedtest
sudo systemctl status speedtest
```

## 验证部署

1. 访问前端应用：`http://your-domain.com`
2. 测试API端点：`http://your-domain.com/api/health`

## 故障排除

### 常见问题

1. **前端无法连接到后端API**
   - 检查API URL配置
   - 确保CORS设置正确
   - 检查网络防火墙设置

2. **后端服务启动失败**
   - 检查日志文件
   - 确保所有依赖已安装
   - 验证端口是否被占用

3. **测试结果不准确**
   - 确保服务器有足够的带宽
   - 检查服务器负载
   - 验证测试文件是否正确生成

### 日志位置

- 后端日志：`/path/to/speedtest/backend/speedtest.log`
- Nginx日志：`/var/log/nginx/access.log`和`/var/log/nginx/error.log`
- 系统服务日志：`journalctl -u speedtest`

## 性能优化

1. **增加工作进程数量**
   
   根据服务器CPU核心数调整Gunicorn工作进程数量：
   
   ```bash
   gunicorn -w <核心数*2> -k uvicorn.workers.UvicornWorker app:app -b 0.0.0.0:5000
   ```

2. **启用Nginx缓存**
   
   为静态资源添加缓存配置：
   
   ```nginx
   location /static/ {
       expires 30d;
       add_header Cache-Control "public, max-age=2592000";
   }
   ```

3. **优化测试文件存储**
   
   将测试文件存储在快速存储设备上，如SSD。

## 安全建议

1. 启用HTTPS
2. 实施速率限制，防止API滥用
3. 定期更新依赖包
4. 考虑添加基本的认证机制