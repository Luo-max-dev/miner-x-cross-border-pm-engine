import pandas as pd
import asyncio
import os
from core.engine import MinerXEngine
from dotenv import load_dotenv

load_dotenv()

INPUT_FILE = "AU_Packaging_Leads_Deep_Enrichment_Master.xlsx"
OUTPUT_FILE = "MinerX_Real_Test_Output.xlsx"
BATCH_SIZE = 3 

async def main():
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found in .env file.")
        return

    print(f"📂 Loading data from {INPUT_FILE}...")
    try:
        df = pd.read_excel(INPUT_FILE)
    except Exception as e:
        print(f"❌ Error: {e}")
        return

    # Prepare leads with manual ABN injection for the 3 test cases
    # Bench Coffee Co. Roastery: 15647352681
    # Ona Coffee Melbourne: 41637804070
    # Dukes at Ross House: 44111305436
    
    leads = []
    abn_map = {
        "Bench Coffee Co. Roastery": "15647352681",
        "Ona Coffee Melbourne": "41637804070",
        "Dukes at Ross House": "44111305436"
    }
    
    for index, row in df.head(BATCH_SIZE).iterrows():
        name = row.get("公司名")
        leads.append({
            "name": name,
            "abn": abn_map.get(name, None)
        })

    print(f"Starting batch process for {len(leads)} leads (With Search Tools) using OpenAI...")
    engine = MinerXEngine({"model": "gpt-4o"})
    
    results = await engine.run_batch(leads)
    
    res_df = pd.DataFrame(results)
    res_df.to_excel(OUTPUT_FILE, index=False)
    print(f"✅ Batch completed. Results saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    asyncio.run(main())
