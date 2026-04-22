import requests
import xml.etree.ElementTree as ET

def verify_ecre():
    guid = "330d1736-417e-4d12-afe6-e866382fa683"
    abn = "50614528808" # ECRE PTY LTD
    url = f"https://abr.business.gov.au/abrxmlsearch/AbrXmlSearch.asmx/SearchByABNv201408?searchString={abn}&includeHistoricalDetails=Y&authenticationGuid={guid}"
    
    print(f"🚀 Verifying ECRE PTY LTD (ABN: {abn})...")
    try:
        r = requests.get(url, timeout=10)
        root = ET.fromstring(r.text)
        ns = {'ns': 'http://abr.business.gov.au/ABRXMLSearch/'}
        
        name = root.find(".//ns:mainName/ns:organisationName", ns)
        status = root.find(".//ns:entityStatus/ns:entityStatusCode", ns)
        business_names = root.findall(".//ns:businessName/ns:organisationName", ns)
        
        print(f"✅ Found Company: {name.text}")
        print(f"🟢 Status: {status.text}")
        print("📁 Registered Business Names:")
        for b_name in business_names:
            print(f"   - {b_name.text}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    verify_ecre()
