import cv2
import numpy as np
import os
from paddleocr import PPStructureV3

# ============================================================
# INITIALIZE OCR ENGINE (SHARED WITH TABLE EXTRACTION)
# ============================================================
ocr = PPStructureV3(lang='en')

# ============================================================
# EXTRACT PARAGRAPHS FROM IMAGE
# ============================================================
def extract_paragraphs(img, page_idx=0, output_folder='./output'):
    """
    Extract text paragraphs from a page image.
    
    Returns:
        list: List of text strings (paragraphs)
    
    """
    
    # Ensure output folder exists
    os.makedirs(output_folder, exist_ok=True)
    
    # Convert PIL image to OpenCV format (BGR)
    img_cv2 = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    
    # Save temporary image file (PPStructureV3 needs a file path)
    temp_path = os.path.join(output_folder, f'page_{page_idx+1}_temp_text.png')
    cv2.imwrite(temp_path, img_cv2)
    
    # Run OCR with structure detection (pass file path, not array!)
    result = ocr.predict([temp_path])  # Note: needs to be a list of paths
    
    paragraphs = []
    
    # Extract text blocks (skip tables)
    if result and len(result) > 0:
        # Get the first page result
        page_result = result[0]
        
        # Check if parsing_res_list exists
        if 'parsing_res_list' in page_result:
            parsing_res_list = page_result['parsing_res_list']
            
            for block in parsing_res_list:
                # Filter out table content
                # PPStructureV3 labels each block as 'text', 'table', 'figure', etc.
                if hasattr(block, 'label') and block.label != 'table':
                    if hasattr(block, 'content'):
                        text = block.content.strip()
                        
                        if text:  # Only add non-empty text
                            paragraphs.append(text)
                            print(f"    📝 Extracted: {text[:80]}...")  # Preview first 80 chars
    
    # Clean up temp file
    try:
        os.remove(temp_path)
    except:
        pass  # Ignore if file doesn't exist
    
    return paragraphs