# 网速测试工具

一个用户友好的在线Web网速测试工具，能够准确测量用户的网络下载速度、上传速度、延迟、抖动和丢包率，并以科技、扁平的风格呈现测试结果。

## 功能特点

- **全面的网络测试**: 测量下载速度、上传速度、延迟、抖动和丢包率
- **实时测试进度**: 测试过程中实时显示各项指标的测量进度和当前数值
- **可视化数据展示**: 使用图表直观展示测试数据和历史趋势
- **响应式设计**: 在桌面、平板和手机上都能良好显示和操作
- **详细的测试报告**: 提供测试结果的详细解释和网络优化建议

## 技术栈

### 前端

- **框架**: Vue.js 3 + Composition API
- **路由**: Vue Router 4
- **状态管理**: Pinia
- **UI组件**: Element Plus
- **图表**: Chart.js + Vue-ChartJS
- **构建工具**: Vite

### 后端

- **框架**: FastAPI
- **异步处理**: asyncio
- **测试**: pytest
- **文档**: Swagger UI (自动生成)

## 项目结构

```
/speedtest
  /frontend          # Vue.js 前端项目
    /public
    /src
      /assets        # 静态资源
      /components    # Vue组件
      /views         # 页面视图
      /store         # Pinia状态管理
      /utils         # 工具函数
      App.vue        # 根组件
      main.js        # 入口文件
    package.json     # 前端依赖
    vite.config.js   # Vite配置
  
  /backend           # Python后端项目
    /api             # API接口
    /services        # 业务逻辑
    /models          # 数据模型
    /utils           # 工具函数
    /tests           # 测试代码
    app.py           # 主应用
    config.py        # 配置文件
    requirements.txt # 后端依赖
  
  /docs              # 文档
    api_docs.md      # API文档
    deployment.md    # 部署文档
    test_report.md   # 测试报告
```

## 快速开始

### 前端开发

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

### 后端开发

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 启动开发服务器
python app.py
```

## 部署

详细的部署说明请参阅 [部署文档](docs/deployment.md)。

## API文档

API接口的详细说明请参阅 [API文档](docs/api_docs.md)。

## 测试报告

性能和功能测试的结果请参阅 [测试报告](docs/test_report.md)。

## 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add some amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

## 许可证

本项目采用 MIT 许可证 - 详情请参阅 [LICENSE](LICENSE) 文件。

## 联系方式

如有问题或建议，请通过以下方式联系我们：

- 电子邮件: support@speedtest.example.com
- 项目主页: https://github.com/yourusername/speedtest