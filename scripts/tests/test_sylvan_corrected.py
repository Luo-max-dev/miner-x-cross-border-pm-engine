import asyncio
import os
from core.engine import MinerXEngine
from dotenv import load_dotenv

load_dotenv()

async def retest_sylvan_correct():
    target_name = "Sylvan International Logistics Pty Ltd"
    # User corrected ABN: 70 627 652 966
    target_abn = "70627652966"
    
    print(f"🕵️ RE-STARTING Deep Detective Run with CORRECT ABN: {target_abn}")
    
    engine = MinerXEngine({"model": "gpt-4o"})
    
    lead_data = {
        "name": target_name,
        "abn": target_abn
    }
    
    result = await engine.process_single_lead(lead_data)
    
    print("\n" + "="*60)
    print(f"🏆 CORRECTED DETECTIVE REPORT: {target_name}")
    print("="*60)
    print(f"ABN Status: {result.get('ABN Status')}")
    print(f"Decision Maker: {result.get('Decision Maker')}")
    print(f"Verified Email: {result.get('Verified Email')}")
    print(f"Confidence Score: {result.get('Confidence Score')}/100")
    print("\n--- NEW DISCOVERY LOG ---")
    print(result.get("Discovery Log"))
    print("="*60)

if __name__ == "__main__":
    asyncio.run(retest_sylvan_correct())
