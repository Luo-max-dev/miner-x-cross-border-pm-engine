import asyncio
import pandas as pd
import os
import xml.etree.ElementTree as ET
import requests

class ABNValidator:
    def __init__(self, guid):
        self.guid = guid
        self.url = "https://abr.business.gov.au/abrxmlsearch/AbrXmlSearch.asmx/SearchByABNv201408"

    def validate(self, abn):
        if not self.guid or not abn: return {"status": "Error", "name": "N/A"}
        params = {'searchString': abn, 'includeHistoricalDetails': 'N', 'authenticationGuid': self.guid}
        try:
            r = requests.get(self.url, params=params, timeout=10)
            root = ET.fromstring(r.text)
            ns = {'ns': 'http://abr.business.gov.au/ABRXMLSearch/'}
            name_node = root.find(".//ns:mainName/ns:organisationName", ns)
            status_node = root.find(".//ns:entityStatus/ns:entityStatusCode", ns)
            if name_node is not None:
                return {"status": status_node.text, "name": name_node.text}
            return {"status": "Not Found", "name": "N/A"}
        except Exception as e:
            return {"status": f"Error: {e}", "name": "N/A"}

async def process_lead(lead_row, validator):
    company = lead_row['公司名']
    abn = lead_row.get('ABN', '')
    
    print(f"🚀 Processing Lead: {company}")
    
    # 1. Real ABN Check
    abn_result = validator.validate(abn)
    print(f"   [ABN Check] Result: {abn_result['status']} | Official Name: {abn_result['name']}")
    
    # 2. Score Calculation
    score = 0
    if abn_result['status'] == 'Active': score += 30
    # Simulate other checks (SMTP, LinkedIn)
    score += 55 # Mocking other checks passed
    
    return {
        "Company": company,
        "ABN": abn,
        "Official Name": abn_result['name'],
        "ABN Status": abn_result['status'],
        "Confidence Score": score,
        "Lead Email": lead_row['验证邮箱 (Verified/Pattern)'],
        "Website": lead_row['官网']
    }

async def main():
    guid = "330d1736-417e-4d12-afe6-e866382fa683"
    validator = ABNValidator(guid)
    
    # Data from the provided Excel file (first 2 rows)
    leads_to_test = [
        {"公司名": "Bench Coffee Co. Roastery", "ABN": "15647352681", "验证邮箱 (Verified/Pattern)": "benjamin@benchcoffee.co", "官网": "benchcoffee.co"},
        {"公司名": "Ona Coffee Melbourne", "ABN": "41637804070", "验证邮箱 (Verified/Pattern)": "sasa@onacoffee.com.au", "官网": "onacoffee.com.au"}
    ]
    
    results = []
    for lead in leads_to_test:
        res = await process_lead(lead, validator)
        results.append(res)
        await asyncio.sleep(1) # Be polite
        
    df_res = pd.DataFrame(results)
    df_res.to_excel("MinerX_Real_Test_Output.xlsx", index=False)
    print("\n✅ Real Test Completed! Output saved to: MinerX_Real_Test_Output.xlsx")
    print(df_res[["Company", "Official Name", "ABN Status", "Confidence Score"]].to_string())

if __name__ == "__main__":
    asyncio.run(main())
