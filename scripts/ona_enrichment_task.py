import asyncio
import os
from core.engine import MinerXEngine
from core.memory_manager import MemoryManager
from dotenv import load_dotenv

load_dotenv()

async def run_ona_enrichment():
    print("🔥 [Miner-X] Starting Dedicated Enrichment for: ONA COFFEE MELBOURNE")
    
    # 1. Initialize Components
    engine = MinerXEngine({"model": "openai/gpt-4o"})
    memory = MemoryManager()
    
    # 2. Target Lead Data
    lead_data = {
        "name": "Ona Coffee Melbourne",
        "abn": "41637804070",
        "website": "https://onacoffee.com.au"
    }

    # 3. Process
    try:
        # Check memory first (De-dupe logic)
        existing = memory.get_recent_learnings()
        print(f"🧠 Optimization Context: {existing}")
        
        result = await engine.process_single_lead(lead_data)
        
        print("\n--- Final Output ---")
        print(f"🏢 Official Name: {result['company']}")
        print(f"📧 Verified Email: {result['verified_email']}")
        print(f"📈 Confidence: {result['confidence_score']}/100")
        print(f"📝 Analysis: {result['research'][:200]}...")
        
        # Note: The engine already logs LRN/ERR/REF internally in V4.5
        print("\n✅ Data synced to Team Knowledge Hub and Self-Updating Memory.")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    asyncio.run(run_ona_enrichment())
