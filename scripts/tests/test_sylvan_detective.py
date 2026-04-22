import asyncio
import os
from core.engine import MinerXEngine
from dotenv import load_dotenv

load_dotenv()

async def test_sylvan():
    target_name = "Sylvan International Logistics Pty Ltd"
    # ABN for Sylvan International Logistics Pty Ltd is 33 623 047 386
    target_abn = "33623047386"
    
    print(f"🕵️ Starting Deep Detective Run for: {target_name}")
    print(f"Step 1: Initializing Miner-X V5.0 (Detective Mode)...")
    
    engine = MinerXEngine({"model": "gpt-4o"})
    
    lead_data = {
        "name": target_name,
        "abn": target_abn
    }
    
    # Run the full detective pipeline: Brand Detection -> OSINT -> Email Verification
    result = await engine.process_single_lead(lead_data)
    
    print("\n" + "="*60)
    print(f"🏆 DETECTIVE REPORT: {target_name}")
    print("="*60)
    print(f"ABN Status: {result.get('ABN Status')}")
    print(f"Decision Maker: {result.get('Decision Maker')}")
    print(f"Verified Email: {result.get('Verified Email')}")
    print(f"Confidence Score: {result.get('Confidence Score')}/100")
    print("\n--- DISCOVERY LOG & EVIDENCE ---")
    print(result.get("Discovery Log"))
    print("="*60)

if __name__ == "__main__":
    asyncio.run(test_sylvan())
