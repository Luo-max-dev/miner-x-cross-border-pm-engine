import asyncio
import os
from core.engine import MinerXEngine
from dotenv import load_dotenv

load_dotenv()

async def test_pureko():
    target_name = "Pureko Pty Ltd"
    target_abn = "24663941900" # Verified via Terms of Use search
    
    print(f"🚀 [Miner-X V5.5] Testing Targeted Domain: pureko.com.au")
    print(f"Using Legal Identity: {target_name} (ABN: {target_abn})")
    
    engine = MinerXEngine({"model": "gpt-4o"})
    
    lead_data = {
        "name": target_name,
        "abn": target_abn
    }
    
    # Run the detective pipeline
    result = await engine.process_single_lead(lead_data)
    
    print("\n" + "="*70)
    print(f"🏆 PUREKO INVESTIGATION REPORT")
    print("="*70)
    print(f"ABN Status: {result.get('ABN Status')}")
    print(f"Decision Maker: {result.get('Decision Maker')}")
    print(f"Verified Email: {result.get('Verified Email')}")
    print(f"Confidence Score: {result.get('Confidence Score')}/100")
    print("\n--- INSIGHTS & DISCOVERY ---")
    print(result.get("Discovery Log"))
    print("="*70)

if __name__ == "__main__":
    asyncio.run(test_pureko())
