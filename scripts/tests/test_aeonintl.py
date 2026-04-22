import asyncio
import os
from core.engine import MinerXEngine
from dotenv import load_dotenv

async def test_specific_company():
    load_dotenv()
    
    # 初始化引擎
    # 默认使用 .env 中的 MODEL_NAME 或 gpt-4o
    engine = MinerXEngine({"model": os.getenv("MODEL_NAME", "gpt-4o")})
    
    lead_data = {
        "name": "Aeonintl pty ltd",
        "abn": None  # 引擎会自动尝试通过搜索定位 ABN
    }
    
    print(f"🔍 开始对 {lead_data['name']} 进行测试挖掘...")
    
    try:
        result = await engine.process_single_lead(lead_data)
        
        print("\n" + "="*50)
        print("🎯 挖掘结果预览")
        print("="*50)
        print(f"公司名称: {result.get('Company')}")
        print(f"ABN 状态: {result.get('ABN Status')}")
        print(f"置信度评分: {result.get('Confidence Score')}/100")
        print(f"决策者锁定: {result.get('Decision Maker')}")
        print("\n[研究报告摘要]:")
        print(result.get('Research')[:500] + "...")
        print("="*50)
        
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {e}")

if __name__ == "__main__":
    asyncio.run(test_specific_company())
