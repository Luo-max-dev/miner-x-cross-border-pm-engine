import asyncio
import os
import json
from tools.email_hunter import verify_decision_maker_email
from dotenv import load_dotenv

load_dotenv()

async def targeted_verify_joe():
    target_name = "Pureko Pty Ltd"
    # From LinkedIn research, Joe Q (Zhuoheng Qin) is the associated owner/manager
    # We'll try the common name 'Joe' or 'Zhuoheng'
    names = ["Joe Q", "Zhuoheng Qin"]
    domain = "pureko.com.au"
    
    print(f"🎯 [Internal Probe] Verifying owner for: {target_name} ({domain})")
    
    for name in names:
        print(f"\nProbing: {name}...")
        query = json.dumps({"full_name": name, "domain": domain})
        result = await asyncio.to_thread(verify_decision_maker_email, query)
        print(f"Result: {result}")

if __name__ == "__main__":
    asyncio.run(targeted_verify_joe())
