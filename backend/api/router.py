from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import time
import uuid

from services.speed_test import SpeedTestService
from services.ping_test import PingTestService

router = APIRouter()
speed_test_service = SpeedTestService()
ping_test_service = PingTestService()

# 请求模型
class TestRequest(BaseModel):
    client_id: Optional[str] = None
    test_type: Optional[List[str]] = ["ping", "download", "upload", "jitter", "packet_loss"]

# 响应模型
class TestResult(BaseModel):
    test_id: str
    timestamp: float
    download: Optional[float] = None
    upload: Optional[float] = None
    ping: Optional[float] = None
    jitter: Optional[float] = None
    packet_loss: Optional[float] = None
    details: Dict[str, Any] = {}

# 测试状态模型
class TestStatus(BaseModel):
    test_id: str
    status: str
    progress: float
    current_stage: str
    timestamp: float
    partial_results: Dict[str, Any] = {}

# 存储测试状态和结果
test_sessions = {}

@router.post("/test/start", response_model=TestStatus)
async def start_test(request: TestRequest, background_tasks: BackgroundTasks):
    """
    启动网速测试
    """
    test_id = str(uuid.uuid4())
    timestamp = time.time()
    
    # 初始化测试会话
    test_sessions[test_id] = {
        "status": "initializing",
        "progress": 0.0,
        "current_stage": "准备中",
        "timestamp": timestamp,
        "partial_results": {},
        "test_type": request.test_type,
        "client_id": request.client_id or "anonymous"
    }
    
    # 在后台运行测试
    background_tasks.add_task(run_test, test_id)
    
    return TestStatus(
        test_id=test_id,
        status="initializing",
        progress=0.0,
        current_stage="准备中",
        timestamp=timestamp,
        partial_results={}
    )

@router.get("/test/{test_id}/status", response_model=TestStatus)
async def get_test_status(test_id: str):
    """
    获取测试状态
    """
    if test_id not in test_sessions:
        raise HTTPException(status_code=404, detail="测试会话不存在")
    
    session = test_sessions[test_id]
    
    return TestStatus(
        test_id=test_id,
        status=session["status"],
        progress=session["progress"],
        current_stage=session["current_stage"],
        timestamp=session["timestamp"],
        partial_results=session["partial_results"]
    )

@router.get("/test/{test_id}/result", response_model=TestResult)
async def get_test_result(test_id: str):
    """
    获取测试结果
    """
    if test_id not in test_sessions:
        raise HTTPException(status_code=404, detail="测试会话不存在")
    
    session = test_sessions[test_id]
    
    if session["status"] != "completed":
        raise HTTPException(status_code=400, detail="测试尚未完成")
    
    return TestResult(
        test_id=test_id,
        timestamp=session["timestamp"],
        download=session["partial_results"].get("download"),
        upload=session["partial_results"].get("upload"),
        ping=session["partial_results"].get("ping"),
        jitter=session["partial_results"].get("jitter"),
        packet_loss=session["partial_results"].get("packet_loss"),
        details=session["partial_results"].get("details", {})
    )

@router.get("/test/generate-files")
async def generate_test_files():
    """
    生成测试文件
    """
    try:
        files = await speed_test_service.generate_test_files()
        return {"status": "success", "files": files}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"生成测试文件失败: {str(e)}")

# 后台测试任务
async def run_test(test_id: str):
    """
    运行测试任务
    """
    session = test_sessions[test_id]
    test_types = session["test_type"]
    
    try:
        # 更新状态为运行中
        session["status"] = "running"
        
        # 测试延迟和抖动
        if "ping" in test_types or "jitter" in test_types or "packet_loss" in test_types:
            session["current_stage"] = "测量网络延迟和抖动"
            session["progress"] = 10.0
            
            ping_results = await ping_test_service.run_ping_test()
            
            if "ping" in test_types:
                session["partial_results"]["ping"] = ping_results["ping"]
            
            if "jitter" in test_types:
                session["partial_results"]["jitter"] = ping_results["jitter"]
            
            if "packet_loss" in test_types:
                session["partial_results"]["packet_loss"] = ping_results["packet_loss"]
            
            session["progress"] = 30.0
        
        # 测试下载速度
        if "download" in test_types:
            session["current_stage"] = "测量下载速度"
            session["progress"] = 40.0
            
            download_speed = await speed_test_service.test_download_speed()
            session["partial_results"]["download"] = download_speed
            
            session["progress"] = 70.0
        
        # 测试上传速度
        if "upload" in test_types:
            session["current_stage"] = "测量上传速度"
            session["progress"] = 80.0
            
            upload_speed = await speed_test_service.test_upload_speed()
            session["partial_results"]["upload"] = upload_speed
            
            session["progress"] = 95.0
        
        # 添加详细信息
        session["partial_results"]["details"] = {
            "client_id": session["client_id"],
            "test_types": test_types,
            "timestamp": time.time()
        }
        
        # 更新状态为完成
        session["status"] = "completed"
        session["progress"] = 100.0
        session["current_stage"] = "测试完成"
        
    except Exception as e:
        # 更新状态为失败
        session["status"] = "failed"
        session["current_stage"] = f"测试失败: {str(e)}"
        raise e