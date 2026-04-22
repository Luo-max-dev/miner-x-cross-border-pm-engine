import os
import requests
import json
from typing import List, Dict, Any, Optional
from bs4 import BeautifulSoup
import time

class MinerXBrowser:
    """
    Encapsulated Browser Engine for Miner-X, 
    mimicking the assistant's web_search and web_fetch capabilities.
    """
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9"
        }
        # Fallback to a dedicated API if available (e.g., Exa or Serper)
        self.exa_api_key = os.getenv("EXA_API_KEY")

    def search(self, query: str, num_results: int = 5) -> List[Dict[str, str]]:
        """
        Advanced search logic.
        """
        print(f"🔍 [BrowserEngine] Searching for: {query}")
        
        # If Exa is provided, use high-quality neural search
        if self.exa_api_key:
            try:
                url = "https://api.exa.ai/search"
                payload = {
                    "query": query,
                    "useAutoprompt": True,
                    "numResults": num_results
                }
                headers = {"x-api-key": self.exa_api_key, "Content-Type": "application/json"}
                response = requests.post(url, json=payload, headers=headers)
                results = response.json().get("results", [])
                return [{"title": r['title'], "url": r['url'], "snippet": r.get('text', '')} for r in results]
            except Exception as e:
                print(f"⚠️ Exa search failed: {e}, falling back...")

        # Fallback to DuckDuckGo (Optimized)
        try:
            from langchain_community.tools import DuckDuckGoSearchRun
            search = DuckDuckGoSearchRun()
            raw_res = search.run(query)
            return [{"title": "Search Result", "url": "N/A", "snippet": raw_res}]
        except Exception as e:
            return [{"title": "Error", "url": "N/A", "snippet": str(e)}]

    def fetch(self, url: str) -> str:
        """
        Mimics web_fetch by extracting clean text content.
        """
        if not url or url == "N/A": return ""
        
        print(f"🌐 [BrowserEngine] Fetching: {url}")
        try:
            # Check if local Firecrawl is running (Project Context mentions localhost:8000)
            try:
                firecrawl_res = requests.post("http://localhost:8000/scrape", json={"url": url}, timeout=5)
                if firecrawl_res.status_code == 200:
                    return firecrawl_res.json().get("data", {}).get("markdown", "")
            except:
                pass # Local scraper not active

            # Traditional scrape with boilerplate removal
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Remove scripts and styles
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
            
            # Get text and clean up whitespace
            text = soup.get_text(separator='\n')
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            clean_text = '\n'.join(chunk for chunk in chunks if chunk)
            
            return clean_text[:5000] # Limit to 5k chars for LLM context
        except Exception as e:
            return f"Error fetching {url}: {str(e)}"

# --- CrewAI Tool Wrapper ---
from langchain.tools import tool

browser = MinerXBrowser()

@tool("advanced_search")
def advanced_search(query: str):
    """Search the web for real-time information about Australian companies, people, or ABN details."""
    results = browser.search(query)
    return json.dumps(results, indent=2)

@tool("deep_fetch")
def deep_fetch(url: str):
    """Fetch the full content of a specific webpage to find emails, names, or business details."""
    return browser.fetch(url)
