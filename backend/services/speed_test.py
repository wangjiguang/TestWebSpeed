import os
import time
import random
import asyncio
import logging
from typing import List, Dict, Any
import aiofiles
import aiofiles.os

from config import TEST_FILE_SIZES

logger = logging.getLogger(__name__)

class SpeedTestService:
    """
    网络速度测试服务
    """
    def __init__(self):
        self.test_files_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "test_files")
        self.ensure_test_files_dir()
    
    def ensure_test_files_dir(self):
        """
        确保测试文件目录存在
        """
        if not os.path.exists(self.test_files_dir):
            os.makedirs(self.test_files_dir)
    
    async def generate_test_files(self) -> List[str]:
        """
        生成测试文件
        """
        logger.info("生成测试文件")
        file_paths = []
        
        for size in TEST_FILE_SIZES:
            file_name = f"test_{size}.bin"
            file_path = os.path.join(self.test_files_dir, file_name)
            
            # 检查文件是否已存在
            if not os.path.exists(file_path):
                logger.info(f"创建测试文件: {file_name} ({size} 字节)")
                
                # 创建随机数据文件
                async with aiofiles.open(file_path, 'wb') as f:
                    # 每次写入1MB数据，以避免内存问题
                    chunk_size = 1024 * 1024
                    remaining = size
                    
                    while remaining > 0:
                        write_size = min(chunk_size, remaining)
                        data = os.urandom(write_size)
                        await f.write(data)
                        remaining -= write_size
            
            file_paths.append(file_path)
        
        return file_paths
    
    async def test_download_speed(self) -> float:
        """
        测试下载速度
        
        在实际应用中，这里会实现真正的下载速度测试逻辑。
        为了演示，我们使用模拟数据。
        
        返回:
            float: 下载速度 (Mbps)
        """
        logger.info("测试下载速度")
        
        # 确保测试文件存在
        await self.generate_test_files()
        
        # 模拟下载测试
        # 在实际应用中，这里会实现真正的下载测试逻辑
        # 例如，从服务器下载测试文件并测量速度
        
        # 模拟延迟
        await asyncio.sleep(2)
        
        # 返回模拟的下载速度 (20-100 Mbps)
        download_speed = random.uniform(20, 100)
        logger.info(f"下载速度: {download_speed:.2f} Mbps")
        
        return download_speed
    
    async def test_upload_speed(self) -> float:
        """
        测试上传速度
        
        在实际应用中，这里会实现真正的上传速度测试逻辑。
        为了演示，我们使用模拟数据。
        
        返回:
            float: 上传速度 (Mbps)
        """
        logger.info("测试上传速度")
        
        # 模拟上传测试
        # 在实际应用中，这里会实现真正的上传测试逻辑
        # 例如，向服务器上传测试数据并测量速度
        
        # 模拟延迟
        await asyncio.sleep(2)
        
        # 返回模拟的上传速度 (5-50 Mbps)
        upload_speed = random.uniform(5, 50)
        logger.info(f"上传速度: {upload_speed:.2f} Mbps")
        
        return upload_speed