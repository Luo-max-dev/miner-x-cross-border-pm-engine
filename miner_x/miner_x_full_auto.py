import asyncio
import os
import pandas as pd
from core.discovery import LeadDiscovery
from core.engine import MinerXEngine
from dotenv import load_dotenv

load_dotenv()

async def run_autonomous_prospecting(persona: str, target_count: int = 5):
    """
    The Full Cycle: Persona -> Discovery -> Enrichment -> Final Leads
    """
    print(f"\n{'='*50}")
    print(f"🤖 Miner-X V4.5: Autonomous Mode Starting")
    print(f"🎯 Target Persona: {persona}")
    print(f"{'='*50}\n")

    engine = MinerXEngine({"model": "gpt-4o"})
    discoverer = LeadDiscovery(engine.llm)

    # 1. Discovery Phase
    raw_prospects = await discoverer.discover(persona, num_leads=target_count)
    
    # 2. Preparation for Enrichment
    # We add a dummy ABN check or try to find it during research
    leads_to_enrich = []
    for p in raw_prospects:
        leads_to_enrich.append({
            "name": p["name"],
            "abn": None # Engine will try to find it
        })

    # 3. Enrichment Phase
    print(f"\n💎 Starting Deep Enrichment for {len(leads_to_enrich)} prospects...\n")
    final_results = await engine.run_batch(leads_to_enrich)

    # 4. Persistence
    df = pd.DataFrame(final_results)
    output_name = f"Autonomous_Leads_{pd.Timestamp.now().strftime('%m%d_%H%M')}.xlsx"
    df.to_excel(output_name, index=False)

    print(f"\n{'='*50}")
    print(f"✅ Mission Accomplished!")
    print(f"📊 Total Leads Found & Verified: {len(final_results)}")
    print(f"📂 Results saved to: {output_name}")
    print(f"{'='*50}\n")

if __name__ == "__main__":
    # Example Persona: Sustainable Packaging focused Coffee Roasters in Victoria
    target_persona = "Sustainable coffee roasters in Victoria, Australia"
    asyncio.run(run_autonomous_prospecting(target_persona, target_count=3))
