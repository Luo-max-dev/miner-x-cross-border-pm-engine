import asyncio
import os
import json
from core.engine import MinerXEngine
from tools.email_hunter import verify_decision_maker_email
from dotenv import load_dotenv

load_dotenv()

async def targeted_verify_ling_chen():
    target_name = "Sylvan International Logistics Pty Ltd"
    founder_name = "Ling Chen"
    domain = "sylvanlogistics.com.au"
    
    print(f"🎯 [Targeted Probe] Verifying: {founder_name} @ {target_name}")
    print(f"🛡️  Server is SMTP-Protected. Triggering Hybrid Fingerprinting...")
    
    # Directly invoke the encapsulated hunter tool logic to show the "magic"
    query = json.dumps({"full_name": founder_name, "domain": domain})
    
    # Using to_thread because tool calling might be blocking
    result = await asyncio.to_thread(verify_decision_maker_email, query)
    
    print("\n" + "="*70)
    print(f"🏆 HYBRID VERIFICATION RESULT")
    print("="*70)
    print(f"Target: {founder_name}")
    print(f"Domain: {domain}")
    print(f"Verification Output: {result}")
    print("="*70)
    
    if "MATCH FOUND" in result:
        print("\n💡 Insights: The system bypassed the SMTP block by finding public footprints of this email.")
    else:
        print("\n💡 Insights: No public footprint found. This suggests a very high-privacy enterprise setup.")

if __name__ == "__main__":
    asyncio.run(targeted_verify_ling_chen())
