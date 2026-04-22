import os
import asyncio
from typing import List, Dict, Any, Optional
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from tools.au_abn_lookup import ABNValidator
from core.memory_manager import MemoryManager
from tools.browser_engine import advanced_search, deep_fetch
from tools.email_hunter import verify_decision_maker_email

class MinerXEngine:
    def __init__(self, config: Dict[str, Any] = None):
        self.config = config or {}
        self.llm = ChatOpenAI(
            model=self.config.get("model", "gpt-4o"),
            api_key=os.getenv("OPENAI_API_KEY"),
            temperature=0.1 # Low temperature for factual precision
        )
        self.abn_validator = ABNValidator(os.getenv("ABN_GUID", "330d1736-417e-4d12-afe6-e866382fa683"))

    def _create_agents(self) -> List[Agent]:
        # Agent 1: The Brand Detective
        detective = Agent(
            role='Brand & Domain Detective',
            goal='Find the primary consumer website and domain for {company}.',
            backstory='Expert at mapping legal entities to active consumer brands (e.g. ECRE -> Stitch Coffee).',
            llm=self.llm,
            tools=[advanced_search, deep_fetch],
            verbose=True,
            allow_delegation=False
        )
        
        # Agent 2: The OSINT Specialist
        osint = Agent(
            role='Identity Specialist',
            goal='Identify the specific human name of the Founder or CEO of {company}.',
            backstory='Master of finding people through About Us pages, LinkedIn, and Press Releases.',
            llm=self.llm,
            tools=[advanced_search, deep_fetch],
            verbose=True,
            allow_delegation=False
        )
        
        # Agent 3: The Technical Validator
        validator = Agent(
            role='Email Verification Specialist',
            goal='Verify the direct email of the identified leader using SMTP handshakes.',
            backstory='Technical expert who uses verify_decision_maker_email to find REAL contact points.',
            llm=self.llm,
            tools=[verify_decision_maker_email],
            verbose=True,
            allow_delegation=False
        )
        
        return [detective, osint, validator]

    async def process_single_lead(self, lead_data: Dict[str, Any]) -> Dict[str, Any]:
        company_name = lead_data.get("name")
        abn_input = str(lead_data.get("abn", "")).strip().replace(".0", "")
        
        # 1. Official ABN Check (Immutable Fact)
        score = 10 # Base
        abn_status = "Inactive"
        official_name = "N/A"
        if len(abn_input) >= 11:
            try:
                if self.abn_validator.check_active_status(abn_input):
                    abn_status = "Active"
                    score += 30
            except: pass

        # 2. Autonomous Multi-Agent Investigation
        agents = self._create_agents()
        tasks = [
            Task(description=f"Find the main website/domain for {company_name}. Look for brand redirects.", agent=agents[0]),
            Task(description=f"Find the specific name of the Founder/CEO of {company_name}. Output only the name if found.", agent=agents[1]),
            Task(description=f"Generate and verify the email for the person found in the previous task using the domain from the first task.", agent=agents[2])
        ]
        
        crew = Crew(agents=agents, tasks=tasks, process=Process.sequential)
        result_obj = await asyncio.to_thread(crew.kickoff)
        final_report = str(result_obj.raw if hasattr(result_obj, 'raw') else result_obj)
        
        # 3. Dynamic Scoring based on Evidence
        if any(word in final_report.lower() for word in ["founder", "ceo", "owner", "manager", "director"]):
            score += 30
        
        verified_email = "N/A"
        if "MATCH FOUND:" in final_report:
            score += 30
            verified_email = final_report.split("MATCH FOUND:")[1].split()[0]

        return {
            "Company": company_name,
            "Official Name": official_name,
            "ABN Status": abn_status,
            "Decision Maker": "Locked via AI",
            "Verified Email": verified_email,
            "Confidence Score": score,
            "Discovery Log": final_report,
            "Status": "Done" if score >= 90 else "Review"
        }

    async def run_batch(self, leads: List[Dict[str, Any]]):
        results = []
        for lead in leads:
            res = await self.process_single_lead(lead)
            results.append(res)
            await asyncio.sleep(1) # Prevent rate limit
        return results
