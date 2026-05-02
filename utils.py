import re
import pandas as pd

REFERENCE_RANGES = {
    "Hemoglobin": {"min": 12.0, "max": 17.5, "unit": "g/dL", "specialist": "Hematologist", "info": "Low levels may suggest anemia; High levels may suggest polycythemia."},
    "WBC": {"min": 4000, "max": 11000, "unit": "/µL", "specialist": "General Physician / Hematologist", "info": "High levels often indicate infection or inflammation; Low levels may indicate immune suppression."},
    "Platelets": {"min": 150000, "max": 450000, "unit": "/µL", "specialist": "Hematologist", "info": "Low counts (thrombocytopenia) can increase bleeding risk; High counts can increase clotting risk."},
    "Glucose": {"min": 70, "max": 100, "unit": "mg/dL", "specialist": "Endocrinologist", "info": "Persistently high glucose is a risk factor for diabetes and associated cardiovascular issues."},
    "Total Cholesterol": {"min": 0, "max": 200, "unit": "mg/dL", "specialist": "Cardiologist / Internist", "info": "Elevated levels are linked to increased cardiovascular risk."},
    "LDL": {"min": 0, "max": 100, "unit": "mg/dL", "specialist": "Cardiologist", "info": "High 'bad' cholesterol contributes to plaque buildup in arteries."},
    "HDL": {"min": 40, "max": 100, "unit": "mg/dL", "specialist": "Cardiologist", "info": "Low 'good' cholesterol may reduce protection against heart disease."},
}

def extract_date(text):
    # Match common date formats: DD/MM/YYYY, MM/DD/YYYY, YYYY-MM-DD, etc.
    date_patterns = [
        r"(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})",
        r"(\d{4}[/-]\d{1,2}[/-]\d{1,2})"
    ]
    for pattern in date_patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(1)
    return None

def parse_medical_data(text):
    data = {}
    
    # Regex patterns for key parameters
    patterns = {
        "Hemoglobin": r"(?:Hemoglobin|Hb)[\s:]*(\d+\.?\d*)",
        "WBC": r"(?:WBC|White Blood Cells?)[\s:]*(\d+,?\d*)",
        "Platelets": r"(?:Platelets?)[\s:]*(\d+,?\d*)",
        "Glucose": r"(?:Glucose|Blood Sugar)[\s:]*(\d+\.?\d*)",
        "Total Cholesterol": r"(?:Total Cholesterol)[\s:]*(\d+\.?\d*)",
        "LDL": r"(?:LDL)[\s:]*(\d+\.?\d*)",
        "HDL": r"(?:HDL)[\s:]*(\d+\.?\d*)",
    }
    
    for param, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            val_str = match.group(1).replace(",", "")
            try:
                data[param] = float(val_str)
            except ValueError:
                pass
                
    return data

def classify_value(param, value):
    if param not in REFERENCE_RANGES:
        return "N/A"
    
    ref = REFERENCE_RANGES[param]
    if value < ref["min"]:
        return "Low"
    elif value > ref["max"]:
        return "High"
    else:
        return "Normal"

def get_styled_df(data_list):
    if not data_list:
        return pd.DataFrame()
    
    df = pd.DataFrame(data_list)
    
    results = []
    metadata_cols = ["Date", "Source"]
    
    for _, row in df.iterrows():
        for param, value in row.items():
            if param in metadata_cols: continue
            if pd.isna(value): continue
            
            # Ensure it's a known parameter
            if param not in REFERENCE_RANGES: continue
            
            status = classify_value(param, value)
            ref = REFERENCE_RANGES.get(param, {})
            results.append({
                "Date": row.get("Date", "Unknown"),
                "Source": row.get("Source", "Unknown"),
                "Parameter": param,
                "Value": value,
                "Unit": ref.get("unit", ""),
                "Reference Range": f"{ref.get('min', '')} - {ref.get('max', '')}",
                "Status": status,
                "Recommended Specialist": ref.get("specialist", "General Physician"),
                "Educational Note": ref.get("info", "")
            })
            
    return pd.DataFrame(results)
