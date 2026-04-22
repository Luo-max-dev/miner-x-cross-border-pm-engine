import asyncio
import os
from core.engine import MinerXEngine
from dotenv import load_dotenv

async def test_sylvan_logistics():
    load_dotenv()
    
    # 确保 GUID 正确设置
    os.environ["ABN_GUID"] = "330d1736-417e-4d12-afe6-e866382fa683"
    
    # 初始化引擎
    engine = MinerXEngine({"model": "gpt-4o"})
    
    lead_data = {
        "name": "Sylvan international logistics Pty Ltd",
        "abn": None  # 让引擎自动搜索 ABN
    }
    
    print(f"🔍 正在启动 Miner-X 深度挖掘: {lead_data['name']}...")
    
    try:
        result = await engine.process_single_lead(lead_data)
        
        print("\n" + "="*50)
        print("🎯 挖掘结果报告")
        print("="*50)
        print(f"公司名称: {result.get('Company')}")
        print(f"ABN 状态: {result.get('ABN Status')}")
        print(f"置信度评分: {result.get('Confidence Score')}/100")
        print(f"决策者锁定: {result.get('Decision Maker')}")
        print("\n[研究报告摘要]:")
        print(result.get('Research')[:800] + "...")
        print("="*50)
        
    except Exception as e:
        print(f"❌ 挖掘过程中出现错误: {e}")

if __name__ == "__main__":
    asyncio.run(test_sylvan_logistics())
