import os
import cv2
import numpy as np
import pandas as pd
from io import StringIO
from paddleocr import PPStructureV3

# ============================================================
# INITIALIZE TABLE ENGINE
table_engine = PPStructureV3(lang='en')

# ============================================================
# SMART TYPE INFERENCE
def smart_type_inference(df):
    """
    Improved type inference - automatically detects and converts data types.
    
    1. Uses pandas built-in functions (faster, more reliable)
    2. Uses errors='coerce' (invalid → NaN, no crashes)
    3. 50% threshold (handles mixed columns gracefully)
    4. Handles dates, numbers, and text automatically
    5. No need for separate validation - errors are NaN
    
    """
    
    df = df.copy()
    
    for col in df.columns:
        # -----------------------------
        # CLEAN COLUMN
        # -----------------------------
        clean_col = (
            df[col].astype(str)
                   .str.replace(r'[$,]', '', regex=True)  # Remove $ and ,
                   .str.strip()
        )
        
        # -----------------------------
        # TRY DATE CONVERSION
        # -----------------------------
        temp_dates = pd.to_datetime(clean_col, errors='coerce')
        
        # If >50% are valid dates, convert column to datetime
        if temp_dates.notna().sum() > 0.5 * len(df):
            df[col] = temp_dates
            print(f"      Column '{col}': datetime")
            continue
        
        # -----------------------------
        # TRY NUMERIC CONVERSION (AGGRESSIVE CLEANING)
        # -----------------------------
        # Remove all non-digit characters (except minus and dot)
        numeric_clean = clean_col.str.replace(r"[^0-9\.-]", "", regex=True)
        
        # Convert to numeric (invalid → NaN)
        temp_nums = pd.to_numeric(numeric_clean, errors='coerce')
        
        # If >50% are valid numbers, convert column to numeric
        if temp_nums.notna().sum() > 0.5 * len(df):
            df[col] = temp_nums
            print(f"      Column '{col}': {temp_nums.dtype} (auto-cleaned)")
            continue
        
        # -----------------------------
        # PRESERVE TEXT COLUMNS (PARTIAL NUMERIC CONVERSION)
        # -----------------------------
        # Try converting without aggressive cleaning
        temp_nums_raw = pd.to_numeric(clean_col, errors='coerce')
        
        if temp_nums_raw.notna().sum() > 0:
            # Has SOME numbers (but <50%)
            # Convert to numeric anyway (text becomes NaN)
            if temp_nums_raw.isna().any():
                df[col] = temp_nums_raw.astype("float64")
                print(f"      Column '{col}': float64 (mixed, partial conversion)")
            else:
                df[col] = temp_nums_raw.astype("int64")
                print(f"      Column '{col}': int64 (all numeric)")
        else:
            # No numbers at all → keep as string
            print(f"      Column '{col}': string (preserved)")
    
    return df

# ============================================================
# RESIZE IMAGE IF TOO LARGE
# ============================================================
def resize_if_needed(img_cv2, max_size=3000):
    """Resize image if larger than max_size to prevent memory issues."""
    h, w = img_cv2.shape[:2]
    if max(h, w) <= max_size:
        return img_cv2
    scale = max_size / max(h, w)
    return cv2.resize(img_cv2, (int(w * scale), int(h * scale)), interpolation=cv2.INTER_AREA)

# ============================================================
# PREPROCESS IMAGE
# ============================================================
def preprocess_image(img_cv2):
    """Convert to grayscale for better table detection."""
    gray = cv2.cvtColor(img_cv2, cv2.COLOR_BGR2GRAY)
    return gray

# ============================================================
# EXTRACT TABLES FROM PAGE
# ============================================================
def extract_tables(img, page_idx, output_folder, pdf_name):
    """
    Extract tables from a single page image.
    
    Returns:
        tuple: (list of CSV paths, list of table dicts for JSON)
    
    """
    
    os.makedirs(output_folder, exist_ok=True)
    
    # Convert PIL image to OpenCV format
    img_cv2 = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    img_cv2 = resize_if_needed(img_cv2)
    
    # Preprocess (grayscale)
    processed_img = preprocess_image(img_cv2)
    
    # Save temporary processed image
    temp_path = os.path.join(output_folder, f'page_{page_idx+1}_processed.png')
    cv2.imwrite(temp_path, processed_img)
    
    # Run table detection
    result = table_engine.predict([temp_path])
    
    tables = []
    json_tables = []
    
    # Parse detected tables
    if result and 'table_res_list' in result[0] and result[0]['table_res_list']:
        for t_idx, tbl in enumerate(result[0]['table_res_list']):
            print(f"\n    {'='*50}")
            print(f"    TABLE {t_idx+1} (Page {page_idx+1})")
            print(f"    {'='*50}")
            
            html = tbl['pred_html']

            # Add after: html = tbl['pred_html']

            print("\n    🔍 DEBUG INFO:")
            print(f"    Keys in result: {tbl.keys()}")
            print(f"    HTML length: {len(html)} chars")

            # Parse HTML
            html_clean = html.replace('<br>', ' ').replace('\n', '')
            df_list = pd.read_html(StringIO(html_clean))

            if df_list:
                df = df_list[0]
                
                print(f"\n    📋 RAW DATAFRAME (before processing):")
                print(df)
                print(f"\n    Original columns: {df.columns.tolist()}")
                print(f"    Shape: {df.shape}")
            
            try:
                # Clean HTML and convert to DataFrame
                html_clean = html.replace('<br>', ' ').replace('\n', '')
                df_list = pd.read_html(StringIO(html_clean))
                
                if df_list:
                    df = df_list[0]
                    
                    # -----------------------------------------------
                    # FIX HEADER ROW 
                    # -----------------------------------------------
                    # Find row with most non-empty cells (likely header)
                    row_lengths = df.apply(lambda row: row.count(), axis=1)
                    true_header_index = row_lengths.idxmax()
                    
                    # Extract header and data
                    real_header = df.iloc[true_header_index].astype(str).str.strip()
                    df = df.iloc[true_header_index + 1:].reset_index(drop=True)
                    df.columns = real_header
                    
                    # Fill empty cells
                    df = df.fillna("")
                    
                    # -----------------------------------------------
                    # SMART TYPE INFERENCE (Replaces your validation)
                    # -----------------------------------------------
                    print("    🔍 Detecting column types...")
                    df = smart_type_inference(df)
                    
                    # -----------------------------------------------
                    # DISPLAY TABLE
                    # -----------------------------------------------
                    print(f"\n    📊 TABLE PREVIEW:")
                    print(df.to_markdown(index=False, tablefmt="grid"))
                    print(f"\n    Inferred Types: {dict(df.dtypes)}")
                    
                    # -----------------------------------------------
                    # PREPARE JSON DATA 
                    # -----------------------------------------------
                    row_mode = df.astype(str).values.tolist()
                    column_mode = {col: df[col].astype(str).tolist() for col in df.columns}
                    
                    json_tables.append({
                        "table_index": t_idx + 1,
                        "rows": row_mode,
                        "columns": column_mode
                    })
                    
                    # -----------------------------------------------
                    # SAVE CSV
                    # -----------------------------------------------
                    csv_file = os.path.join(
                        output_folder,
                        f'page_{page_idx+1}_table_{t_idx+1}.csv'
                    )
                    df.to_csv(csv_file, index=False)
                    tables.append(csv_file)
                    print(f"    ✅ Saved: {csv_file}")
                    
            except Exception as e:
                print(f"    ❌ Error parsing table: {e}")
    
    else:
        print("    ℹ️  No tables detected")
    
    return tables, json_tables