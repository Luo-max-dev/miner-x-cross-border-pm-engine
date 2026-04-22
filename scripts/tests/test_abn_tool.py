import requests
import xml.etree.ElementTree as ET

def test_abn(abn, guid):
    url = f"https://abr.business.gov.au/abrxmlsearch/ABRXMLSearch.asmx/SearchByABNv201408?searchString={abn}&includeHistoricalDetails=N&authenticationGuid={guid}"
    try:
        res = requests.get(url, timeout=10)
        print(f"Status: {res.status_code}")
        # print(res.text)
        if "Active" in res.text:
            return "Active"
        return "Not Active/Error"
    except Exception as e:
        return str(e)

print(f"Testing Bench Coffee ABN: {test_abn('15647352681', '330d1736-417e-4d12-afe6-e866382fa683')}")
