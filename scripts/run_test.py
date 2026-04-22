import pandas as pd
import asyncio
import os
import random
from core.engine import MinerXEngine
from tqdm import tqdm

# --- Configuration ---
INPUT_FILE = "AU_Packaging_Leads_Deep_Enrichment_Master.xlsx"
OUTPUT_FILE = "MinerX_Test_Results.xlsx"
LIMIT = 3 # Test with 3 rows

async def main():
    print("🛠 Starting Miner-X Test...")
    
    # 1. Initialize Engine
    engine = MinerXEngine({"model": "mock-model"})
    
    # 2. Read Data
    try:
        df = pd.read_excel(INPUT_FILE)
        print(f"📂 Loaded {len(df)} leads from {INPUT_FILE}")
    except Exception as e:
        print(f"❌ Error loading file: {e}")
        return

    # 3. Process
    results = []
    count = 0
    
    # We'll use the top 3 rows for testing
    test_df = df.head(LIMIT)
    
    for index, row in test_df.iterrows():
        lead_data = {
            "name": row.get("Company Name"),
            "abn": str(row.get("ABN")).replace('.0', '') if pd.notna(row.get("ABN")) else None,
            "website": row.get("Website")
        }

        try:
            enriched_data = await engine.process_single_lead(lead_data)
            results.append(enriched_data)
        except Exception as e:
            print(f"⚠️ Error processing {lead_data['name']}: {e}")

    # 4. Save Results
    result_df = pd.DataFrame(results)
    result_df.to_excel(OUTPUT_FILE, index=False)
    print(f"✅ Test completed. Results saved to: {OUTPUT_FILE}")
    print("\n--- Summary ---")
    print(result_df[["company", "verified_email", "confidence_score"]])

if __name__ == "__main__":
    asyncio.run(main())
