import pandas as pd

data = [
    {"Company Name": "Phipony Supply Chain", "ABN": "11000000000", "Website": "https://phipony.com"},
    {"Company Name": "Visy", "ABN": "73000627885", "Website": "https://www.visy.com.au"},
    {"Company Name": "Amcor", "ABN": "62000017362", "Website": "https://www.amcor.com"}
]

df = pd.DataFrame(data)
df.to_excel("AU_Packaging_Leads_Deep_Enrichment_Master.xlsx", index=False)
print("Mock file created: AU_Packaging_Leads_Deep_Enrichment_Master.xlsx")
