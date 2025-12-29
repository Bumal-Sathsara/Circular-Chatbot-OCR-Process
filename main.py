from pdf2image import convert_from_path
import os
from textocr import extract_paragraphs
from tableocr import extract_tables
from saveToJson import save_to_json


PDF_NAME = "testAll_error.pdf"
FILE_NAME = PDF_NAME.replace('.pdf', '')
PDF_PATH = f"./data/dummy/{PDF_NAME}"
OUTPUT_FOLDER = f'./output/{FILE_NAME}'

# Define JSON output path
json_output_path = os.path.join(OUTPUT_FOLDER, f"{FILE_NAME}_full_data.json")


os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Initialize JSON document structure
Json_doc = {
    "File_Name": PDF_NAME,
    "Pages": []
}

print(f"\n{'='*70}")
print(f"PROCESSING PDF: {PDF_NAME}")
print(f"{'='*70}\n")


# Convert ONCE at 300 DPI, reuse for both text & tables
print("Converting PDF to images...")
images = convert_from_path(PDF_PATH, dpi=300)
print(f"✅ Converted {len(images)} pages\n")

# ============================================================
# PROCESS EACH PAGE
for page_idx, img in enumerate(images):
    print(f"{'='*70}")
    print(f"Processing Page {page_idx + 1}/{len(images)}")
    print(f"{'='*70}\n")

    # --------------------------------------------------------
    # EXTRACT PARAGRAPHS (Text)
    # --------------------------------------------------------
    print("  📄 Extracting paragraphs...")
    paragraphs = extract_paragraphs(img, page_idx, OUTPUT_FOLDER)
    
    # Save to .txt file
    txt_file = os.path.join(OUTPUT_FOLDER, f'page_{page_idx+1}_text.txt')
    with open(txt_file, 'w', encoding='utf-8') as f:
        for line in paragraphs:
            f.write(line + "\n\n")
        f.write("\n--- End of Page ---\n")
    
    print(f"  ✅ Saved {len(paragraphs)} paragraphs to {txt_file}\n")

    # --------------------------------------------------------
    # EXTRACT TABLES
    # --------------------------------------------------------
    print("  📊 Extracting tables...")
    csv_files, json_tables = extract_tables(img, page_idx, OUTPUT_FOLDER, PDF_NAME)
    
    if csv_files:
        print(f"  ✅ Saved {len(csv_files)} tables for page {page_idx+1}\n")
    else:
        print(f"  ℹ️  No tables found on page {page_idx+1}\n")
    
    # --------------------------------------------------------
    # UPDATE JSON DOCUMENT
    # --------------------------------------------------------
    Json_doc["Pages"].append({
        "Page_Number": page_idx + 1,
        "Paragraphs": paragraphs,  
        "Tables": json_tables       
    })

# ============================================================
# SAVE FINAL JSON
print(f"{'='*70}")
print("Saving final JSON document...")
print(f"{'='*70}\n")

save_to_json(Json_doc, json_output_path)

print(f"\n{'='*70}")
print("✅ PROCESSING COMPLETE!")
print(f"{'='*70}")
print(f"Output folder: {OUTPUT_FOLDER}")
print(f"JSON file: {json_output_path}")
print(f"{'='*70}\n")