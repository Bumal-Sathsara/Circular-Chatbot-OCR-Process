import json
import os

def save_to_json(data, output_path):
    """
    Save extracted PDF data to JSON file.
    
    Args:
        data: Dictionary containing all extracted data
        output_path: Full path where JSON will be saved
    
    """
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Write JSON with pretty formatting
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            data,
            f,
            indent=4,            
            ensure_ascii=False   
        )
    
    print(f"✅ JSON saved: {output_path}")