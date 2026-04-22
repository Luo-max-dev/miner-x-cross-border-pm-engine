import asyncio
import os
import json
from core.engine import MinerXEngine
from tools.browser_engine import advanced_search, deep_fetch
from dotenv import load_dotenv

load_dotenv()

async def research_target(target_name: str):
    print(f"🕵️ Deep Mining Research: {target_name}")
    
    # 1. Preliminary Search
    print("Step 1: Searching for brand footprint...")
    search_results = advanced_search.invoke(f"{target_name} Australia coffee business model ABN")
    print(f"Results: {search_results[:500]}...")

    # 2. Run MinerX Engine for structured enrichment
    engine = MinerXEngine({"model": "gpt-4o"})
    
    # We try to guess the ABN or let the engine find it
    # I'll search specifically for the ABN first to help the engine
    abn_search = advanced_search.invoke(f"{target_name} ABN lookup Australia")
    
    lead_data = {
        "name": target_name,
        "abn": None # Let engine discover
    }
    
    print("\nStep 2: Executing Miner-X Multi-Agent Enrichment...")
    result = await engine.process_single_lead(lead_data)
    
    print("\n" + "="*50)
    print(f"🏆 RESEARCH COMPLETE: {target_name}")
    print("="*50)
    print(f"ABN Status: {result.get('ABN Status')}")
    print(f"Confidence Score: {result.get('Confidence Score')}%")
    print("\n--- ARCHITECTURE & INSIGHTS ---")
    print(result.get("Research"))
    print("="*50)

if __name__ == "__main__":
    asyncio.run(research_target("Farm2MUG"))
