import asyncio
import os
from core.engine import MinerXEngine
from dotenv import load_dotenv

async def test_with_guid_and_abn():
    load_dotenv()
    
    # 确保 GUID 正确设置（虽然 .env 已经有了，但这里我们明确一下）
    os.environ["ABN_GUID"] = "330d1736-417e-4d12-afe6-e866382fa683"
    
    engine = MinerXEngine({"model": "gpt-4o"})
    
    # 使用搜到的匹配 ABN 进行测试
    lead_data = {
        "name": "Aeon International Pty Ltd", 
        "abn": "28636154473" # 搜寻到的 ABN
    }
    
    print(f"🚀 [Miner-X] 正在使用提供的 GUID 测试挖掘: {lead_data['name']} (ABN: {lead_data['abn']})")
    
    try:
        result = await engine.process_single_lead(lead_data)
        
        print("\n" + "="*50)
        print("🎯 挖掘结果预览 (带 ABN 校验)")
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
    asyncio.run(test_with_guid_and_abn())
