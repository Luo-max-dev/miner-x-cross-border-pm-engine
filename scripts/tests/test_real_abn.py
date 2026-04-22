import requests
import xml.etree.ElementTree as ET

def test_real_abn():
    guid = "330d1736-417e-4d12-afe6-e866382fa683"
    abn = "41637804070" # Ona Coffee Melbourne
    url = f"https://abr.business.gov.au/abrxmlsearch/AbrXmlSearch.asmx/SearchByABNv201408?searchString={abn}&includeHistoricalDetails=N&authenticationGuid={guid}"
    
    print(f"Testing ABN: {abn} with GUID: {guid}")
    try:
        r = requests.get(url, timeout=10)
        print(f"Status: {r.status_code}")
        # print(f"Response: {r.text[:500]}") # Only first 500 chars
        
        root = ET.fromstring(r.text)
        ns = {'ns': 'http://abr.business.gov.au/ABRXMLSearch/'}
        
        name = root.find(".//ns:mainName/ns:organisationName", ns)
        status = root.find(".//ns:entityStatus/ns:entityStatusCode", ns)
        
        if name is not None:
            print(f"Found Company: {name.text}")
            print(f"Status: {status.text}")
        else:
            print("No company found or XML parsing failed.")
            # Print root tag to debug
            print(f"Root tag: {root.tag}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_real_abn()
