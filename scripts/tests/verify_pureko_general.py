import asyncio
import os
import json
from tools.email_hunter import hunter
from dotenv import load_dotenv

load_dotenv()

async def verify_general_email():
    email = "sales@pureko.com.au"
    print(f"🕵️ Verifying general email: {email}")
    status = hunter.verify_hybrid(email)
    print(f"Status: {status}")

if __name__ == "__main__":
    asyncio.run(verify_general_email())
