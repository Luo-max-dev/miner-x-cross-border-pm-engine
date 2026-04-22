import asyncio
from core.engine import MinerXEngine
from dotenv import load_dotenv

load_dotenv()

async def research_farm2mug():
    print("🚀 [Miner-X] Deep Mining Target: FARM2MUG PTY LTD")
    engine = MinerXEngine({"model": "gpt-4o"})
    
    lead_data = {
        "name": "FARM2MUG PTY LTD",
        "abn": "28659610027"
    }
    
    result = await engine.process_single_lead(lead_data)
    
    print("\n" + "="*50)
    print("🏆 FINAL REPORT: FARM2MUG")
    print("="*50)
    print(f"ABN: {lead_data['abn']}")
    print(f"Status: {result.get('ABN Status')}")
    print(f"Score: {result.get('Confidence Score')}%")
    print("\n[AI ARCHITECTURAL ANALYSIS]")
    print(result.get("Research"))
    print("="*50)

if __name__ == "__main__":
    asyncio.run(research_farm2mug())
