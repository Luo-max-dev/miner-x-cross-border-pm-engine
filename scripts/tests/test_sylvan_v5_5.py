import asyncio
import os
from core.engine import MinerXEngine
from dotenv import load_dotenv

load_dotenv()

async def test_sylvan_final_proof():
    target_name = "Sylvan International Logistics Pty Ltd"
    target_abn = "70627652966" # The verified active ABN
    
    print(f"🚀 [Miner-X V5.5] Final Proof Run for: {target_name}")
    print(f"Goal: Prove SMTP-Proof Verification via Hybrid Fingerprinting.")
    
    engine = MinerXEngine({"model": "gpt-4o"})
    
    lead_data = {
        "name": target_name,
        "abn": target_abn
    }
    
    # Run the full pipeline
    result = await engine.process_single_lead(lead_data)
    
    print("\n" + "="*70)
    print(f"🏆 FINAL HYBRID REPORT: {target_name}")
    print("="*70)
    print(f"ABN: {target_abn} -> Status: {result.get('ABN Status')}")
    print(f"Decision Maker: {result.get('Decision Maker')}")
    print(f"Verified Email: {result.get('Verified Email')}")
    print(f"Confidence Score: {result.get('Confidence Score')}/100")
    print(f"Status: {result.get('Status')}")
    print("\n--- DETAILED DISCOVERY LOG ---")
    print(result.get("Discovery Log"))
    print("="*70)

if __name__ == "__main__":
    asyncio.run(test_sylvan_final_proof())
