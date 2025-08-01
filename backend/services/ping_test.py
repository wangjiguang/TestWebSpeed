import asyncio
import random
import logging
import statistics
import subprocess
import platform
import re
from typing import Dict, List, Any

from config import PING_COUNT, PING_TIMEOUT, JITTER_SAMPLE_COUNT

logger = logging.getLogger(__name__)

class PingTestService:
    """
    网络延迟测试服务
    """
    def __init__(self):
        self.target_host = "8.8.8.8"  # 使用Google DNS作为默认目标
    
    async def run_ping_test(self) -> Dict[str, float]:
        """
        运行ping测试，测量延迟、抖动和丢包率
        
        在实际应用中，这里会实现真正的ping测试逻辑。
        为了演示，我们使用模拟数据。
        
        返回:
            Dict[str, float]: 包含ping、jitter和packet_loss的字典
        """
        logger.info(f"开始ping测试，目标: {self.target_host}")
        
        # 在实际应用中，这里会实现真正的ping测试逻辑
        # 例如，使用subprocess调用系统ping命令
        # 或者使用原始套接字实现ICMP ping
        
        # 模拟延迟
        await asyncio.sleep(1)
        
        # 返回模拟的ping结果
        ping_time = random.uniform(10, 100)  # 10-100 ms
        jitter = random.uniform(1, 20)  # 1-20 ms
        packet_loss = random.uniform(0, 5)  # 0-5%
        
        logger.info(f"Ping测试结果 - 延迟: {ping_time:.2f} ms, 抖动: {jitter:.2f} ms, 丢包率: {packet_loss:.2f}%")
        
        return {
            "ping": ping_time,
            "jitter": jitter,
            "packet_loss": packet_loss
        }
    
    async def ping_host(self) -> Dict[str, Any]:
        """
        实际ping主机的方法
        
        这个方法在实际应用中会被使用，但在当前演示中被模拟数据替代。
        保留此方法是为了展示真实实现的方式。
        
        返回:
            Dict[str, Any]: 包含ping结果的字典
        """
        try:
            # 根据操作系统选择ping命令参数
            system = platform.system().lower()
            
            if system == "windows":
                cmd = ["ping", "-n", str(PING_COUNT), "-w", str(int(PING_TIMEOUT * 1000)), self.target_host]
            else:  # Linux, Darwin (macOS)
                cmd = ["ping", "-c", str(PING_COUNT), "-W", str(int(PING_TIMEOUT)), self.target_host]
            
            # 执行ping命令
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            stdout, stderr = await process.communicate()
            
            if process.returncode != 0:
                logger.error(f"Ping命令失败: {stderr.decode()}")
                return {
                    "ping": None,
                    "jitter": None,
                    "packet_loss": 100.0  # 100% 丢包
                }
            
            # 解析ping输出
            output = stdout.decode()
            
            # 提取ping时间
            times = []
            if system == "windows":
                pattern = r"时间=(\d+)ms"  # 中文Windows
                if not re.search(pattern, output):
                    pattern = r"time=(\d+)ms"  # 英文Windows
            else:
                pattern = r"time=(\d+\.\d+) ms"
            
            for match in re.finditer(pattern, output):
                times.append(float(match.group(1)))
            
            # 提取丢包率
            if system == "windows":
                loss_pattern = r"(\d+)% 丢失"  # 中文Windows
                if not re.search(loss_pattern, output):
                    loss_pattern = r"(\d+)% loss"  # 英文Windows
            else:
                loss_pattern = r"(\d+\.?\d*)% packet loss"
            
            loss_match = re.search(loss_pattern, output)
            packet_loss = float(loss_match.group(1)) if loss_match else 100.0
            
            # 计算结果
            if times:
                avg_ping = sum(times) / len(times)
                
                # 计算抖动 (连续ping时间差的平均绝对偏差)
                jitter_samples = []
                for i in range(1, len(times)):
                    jitter_samples.append(abs(times[i] - times[i-1]))
                
                jitter = statistics.mean(jitter_samples) if jitter_samples else 0
            else:
                avg_ping = None
                jitter = None
            
            return {
                "ping": avg_ping,
                "jitter": jitter,
                "packet_loss": packet_loss
            }
            
        except Exception as e:
            logger.error(f"Ping测试异常: {str(e)}")
            return {
                "ping": None,
                "jitter": None,
                "packet_loss": 100.0  # 假设100%丢包
            }