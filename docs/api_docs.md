# 网速测试工具 API 文档

本文档描述了网速测试工具的API接口，供前端应用调用。

## 基本信息

- **基础URL**: `http://your-server-address:5000/api`
- **响应格式**: JSON
- **认证方式**: 无（公开API）

## API 端点

### 1. 启动测试

启动一个新的网速测试会话。

- **URL**: `/test/start`
- **方法**: `POST`
- **请求体**:

```json
{
  "client_id": "可选的客户端标识符",
  "test_type": ["ping", "download", "upload", "jitter", "packet_loss"]
}
```

- **响应**:

```json
{
  "test_id": "唯一的测试ID",
  "status": "initializing",
  "progress": 0.0,
  "current_stage": "准备中",
  "timestamp": 1633432800.123,
  "partial_results": {}
}
```

### 2. 获取测试状态

获取正在进行的测试的状态。

- **URL**: `/test/{test_id}/status`
- **方法**: `GET`
- **URL参数**:
  - `test_id`: 测试ID（从启动测试响应中获取）
- **响应**:

```json
{
  "test_id": "测试ID",
  "status": "running",
  "progress": 45.0,
  "current_stage": "测量下载速度",
  "timestamp": 1633432800.123,
  "partial_results": {
    "ping": 25.5,
    "jitter": 3.2,
    "packet_loss": 0.5
  }
}
```

- **状态值**:
  - `initializing`: 测试正在初始化
  - `running`: 测试正在运行
  - `completed`: 测试已完成
  - `failed`: 测试失败

### 3. 获取测试结果

获取已完成测试的结果。

- **URL**: `/test/{test_id}/result`
- **方法**: `GET`
- **URL参数**:
  - `test_id`: 测试ID（从启动测试响应中获取）
- **响应**:

```json
{
  "test_id": "测试ID",
  "timestamp": 1633432800.123,
  "download": 85.5,
  "upload": 25.3,
  "ping": 18.0,
  "jitter": 3.2,
  "packet_loss": 0.2,
  "details": {
    "client_id": "客户端标识符",
    "test_types": ["ping", "download", "upload", "jitter", "packet_loss"],
    "timestamp": 1633432800.123
  }
}
```

### 4. 生成测试文件

生成用于测试的文件。通常由服务器内部调用，但也可以手动触发。

- **URL**: `/test/generate-files`
- **方法**: `GET`
- **响应**:

```json
{
  "status": "success",
  "files": [
    "/path/to/test_1048576.bin",
    "/path/to/test_5242880.bin",
    "/path/to/test_10485760.bin"
  ]
}
```

## 错误处理

所有API端点在发生错误时都会返回适当的HTTP状态码和错误消息。

- **404 Not Found**: 请求的资源不存在（例如，测试ID无效）
- **400 Bad Request**: 请求参数无效或测试尚未完成
- **500 Internal Server Error**: 服务器内部错误

错误响应格式：

```json
{
  "message": "错误消息",
  "detail": "详细错误信息"
}
```

## 使用示例

### 启动测试并获取结果

1. 启动测试：

```javascript
const response = await fetch('http://your-server-address:5000/api/test/start', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    client_id: 'browser-client',
    test_type: ['ping', 'download', 'upload', 'jitter', 'packet_loss']
  })
});

const data = await response.json();
const testId = data.test_id;
```

2. 轮询测试状态：

```javascript
const pollStatus = async (testId) => {
  const response = await fetch(`http://your-server-address:5000/api/test/${testId}/status`);
  const data = await response.json();
  
  if (data.status === 'completed') {
    // 获取最终结果
    const resultResponse = await fetch(`http://your-server-address:5000/api/test/${testId}/result`);
    return await resultResponse.json();
  } else if (data.status === 'failed') {
    throw new Error('测试失败');
  } else {
    // 继续轮询
    await new Promise(resolve => setTimeout(resolve, 1000));
    return pollStatus(testId);
  }
};

const result = await pollStatus(testId);
console.log('测试结果:', result);
```

## 注意事项

1. 测试会话在服务器内存中保存，服务器重启后会丢失。
2. 测试结果不会永久保存，建议客户端保存重要的测试结果。
3. 为避免服务器负载过高，建议限制并发测试数量。