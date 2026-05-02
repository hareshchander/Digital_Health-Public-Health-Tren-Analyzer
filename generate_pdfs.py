import fitz  # PyMuPDF

def create_sample_pdf(filename, date, glucose_val, ldl_val):
    doc = fitz.open()
    page = doc.new_page()
    
    # Define some coordinates
    y = 50
    
    # Header
    page.insert_text((50, y), "CITY GENERAL HOSPITAL - LABORATORY SERVICES", fontsize=16, color=(0, 0, 0.5))
    y += 40
    
    page.insert_text((50, y), f"Patient: John Doe", fontsize=12)
    page.insert_text((400, y), f"Date: {date}", fontsize=12)
    y += 20
    page.insert_text((50, y), "ID: P-998877", fontsize=12)
    y += 40
    
    # Table Header
    page.insert_text((50, y), "Test Description", fontsize=12)
    page.insert_text((250, y), "Result", fontsize=12)
    page.insert_text((350, y), "Units", fontsize=12)
    page.insert_text((450, y), "Ref. Range", fontsize=12)
    y += 10
    page.draw_line((50, y), (550, y))
    y += 20
    
    # Data Rows
    rows = [
        ("Hemoglobin", "14.2", "g/dL", "12.0 - 17.5"),
        ("WBC", "7200", "/µL", "4000 - 11000"),
        ("Platelets", "210000", "/µL", "150000 - 450000"),
        ("Glucose", str(glucose_val), "mg/dL", "70 - 100"),
        ("Total Cholesterol", "185", "mg/dL", "< 200"),
        ("LDL", str(ldl_val), "mg/dL", "< 100"),
        ("HDL", "52", "mg/dL", "> 40")
    ]
    
    for desc, res, unit, ref in rows:
        page.insert_text((50, y), desc)
        page.insert_text((250, y), res)
        page.insert_text((350, y), unit)
        page.insert_text((450, y), ref)
        y += 20
    
    y += 40
    page.insert_text((50, y), "Status: Final Report", fontsize=10)
    y += 20
    page.insert_text((50, y), "Disclaimer: For informational purposes only.", fontsize=8)
    
    doc.save(filename)
    doc.close()
    print(f"Created {filename}")

if __name__ == "__main__":
    create_sample_pdf("medical_report_july.pdf", "10/07/2026", 92, 95)
    create_sample_pdf("medical_report_august.pdf", "15/08/2026", 115, 110)
