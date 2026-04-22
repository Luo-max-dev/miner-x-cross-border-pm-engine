import os
import json
from typing import List, Dict, Any
from tools.browser_engine import browser

class LeadDiscovery:
    """
    Discovery Engine: Find new companies based on a Persona.
    """
    def __init__(self, llm):
        self.llm = llm

    async def discover(self, persona: str, num_leads: int = 10) -> List[Dict[str, str]]:
        """
        Uses semantic search to find companies matching the DNA.
        """
        print(f"📡 [Discovery] Hunting for leads matching: {persona}")
        
        # Step 1: Generate search queries based on persona
        prompt = f"""
        Given the user persona: '{persona}', generate 3 specific search queries 
        to find company websites in Australia that match this profile.
        Format as a simple JSON list of strings.
        """
        queries_raw = self.llm.invoke(prompt).content
        try:
            # Simple cleanup for JSON
            if "```json" in queries_raw:
                queries_raw = queries_raw.split("```json")[1].split("```")[0].strip()
            queries = json.loads(queries_raw)
        except:
            queries = [f"{persona} companies Australia", f"best {persona} brands NSW"]

        # Step 2: Execute search for each query
        raw_leads = []
        for q in queries:
            results = browser.search(q, num_results=10)
            for r in results:
                if "url" in r and r["url"] != "N/A":
                    raw_leads.append({
                        "name": r["title"].split("-")[0].strip(),
                        "domain": r["url"]
                    })
        
        # Step 3: LLM Filter & Deduplicate
        # (Simple unique by domain for now)
        unique_leads = {}
        for lead in raw_leads:
            domain = lead["domain"].split("//")[-1].split("/")[0]
            if domain not in unique_leads:
                unique_leads[domain] = lead
        
        final_list = list(unique_leads.values())[:num_leads]
        print(f"✅ [Discovery] Found {len(final_list)} unique potential leads.")
        return final_list
