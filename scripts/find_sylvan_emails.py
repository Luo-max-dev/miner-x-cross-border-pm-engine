import asyncio
import os
from tools.verification_suite import VerificationSuite

def generate_patterns(first, last, domain):
    first = first.lower()
    last = last.lower()
    return [
        f"{first}@{domain}",
        f"{last}@{domain}",
        f"{first}.{last}@{domain}",
        f"{first[0]}{last}@{domain}",
        f"{first}{last[0]}@{domain}",
        f"{last}.{first}@{domain}"
    ]

async def find_emails():
    domains = ["sylvanlogistics.com.au", "sylvanlogistics.com"]
    candidates = [
        ("Ling", "Chen"),
        ("Darren", "Hu")
    ]
    
    verifier = VerificationSuite()
    results = []
    
    for domain in domains:
        print(f"--- Testing Domain: {domain} ---")
        # Test specific names
        for first, last in candidates:
            patterns = generate_patterns(first, last, domain)
            for email in patterns:
                if verifier.verify_smtp(email):
                    print(f"✅ FOUND VALID SMTP: {email}")
                    results.append(email)
        
        # Test generics
        generics = ["operations", "info", "sales", "admin"]
        for g in generics:
            email = f"{g}@{domain}"
            if verifier.verify_smtp(email):
                print(f"✅ FOUND GENERIC: {email}")
                results.append(email)

    return results

if __name__ == "__main__":
    import sys
    # Since the tools might need to be in path
    sys.path.append(os.getcwd())
    emails = asyncio.run(find_emails())
    print("\nFinal Candidates:", emails)
