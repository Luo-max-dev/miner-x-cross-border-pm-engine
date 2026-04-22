import smtplib
import dns.resolver
import json
from typing import List, Optional
from langchain.tools import tool

class EmailHunter:
    def __init__(self):
        self.patterns = [
            "{first}@{domain}",
            "{first}.{last}@{domain}",
            "{first}{last}@{domain}",
            "{f}{last}@{domain}",
            "{first}{l}@{domain}"
        ]

    def generate_candidates(self, first_name: str, last_name: str, domain: str) -> List[str]:
        first = first_name.lower().strip()
        last = last_name.lower().strip()
        domain = domain.lower().strip().replace("http://", "").replace("https://", "").split("/")[0]
        
        candidates = []
        for p in self.patterns:
            candidates.append(p.format(first=first, last=last, f=first[0], l=last[0], domain=domain))
        return list(set(candidates))

    def verify_smtp(self, email: str) -> bool:
        """
        Performs an SMTP handshake to see if the mailbox exists.
        """
        domain = email.split('@')[1]
        try:
            records = dns.resolver.resolve(domain, 'MX')
            mx_record = str(records[0].exchange)
            server = smtplib.SMTP(timeout=10)
            server.connect(mx_record)
            server.helo(server.local_hostname)
            server.mail('verify@gmail.com')
            code, message = server.rcpt(email)
            server.quit()
            return code == 250
        except:
            return False

    def verify_via_search(self, email: str) -> bool:
        """
        Fallback: Search the web for the literal email string.
        """
        from tools.browser_engine import browser
        # Use simple search logic
        results = browser.search(f'"{email}"', num_results=3)
        for r in results:
            content = (r.get('snippet', '') + r.get('title', '')).lower()
            if email.lower() in content:
                return True
        return False

    def verify_hybrid(self, email: str) -> str:
        """
        Try SMTP first, if fails, try Search Verification.
        """
        if self.verify_smtp(email):
            return "VERIFIED_VIA_SMTP"
        if self.verify_via_search(email):
            return "VERIFIED_VIA_SEARCH_FOOTPRINT"
        return "UNVERIFIED"

hunter = EmailHunter()

@tool("verify_decision_maker_email")
def verify_decision_maker_email(query: str):
    """
    Input a JSON string containing 'full_name' and 'domain'. 
    Example: {"full_name": "John Doe", "domain": "example.com"}
    Uses Hybrid Verification (SMTP + Search Fingerprinting) to find REAL emails.
    """
    try:
        data = json.loads(query)
        full_name = data.get("full_name")
        domain = data.get("domain")
        
        if not full_name or not domain:
            return "Error: Both 'full_name' and 'domain' are required."
            
        parts = full_name.split()
        first = parts[0]
        last = parts[-1] if len(parts) > 1 else ""
        candidates = hunter.generate_candidates(first, last, domain)
        
        for email in candidates:
            status = hunter.verify_hybrid(email)
            if status != "UNVERIFIED":
                return f"MATCH FOUND: {email} ({status})"
        
        return "No verified email found. Server might be protected and no public footprint found."
    except Exception as e:
        return f"Error: {e}"
