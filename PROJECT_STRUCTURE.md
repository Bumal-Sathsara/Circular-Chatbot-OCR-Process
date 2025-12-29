# Project Structure

## Core Files

### main.py
Main entry point for table extraction. Extracts tables from PDFs with spatial column sorting.

### extract_text_only.py
Standalone script for text extraction. Run separately from table extraction.

### table_pipeline.py
TablePipeline class - extracts tables using PPStructureV3 with:
- Spatial column sorting (left-to-right)
- Automatic type detection (int/float/string)
- Merged cell handling

### text_extractor.py
TextExtractor class - extracts text paragraphs using PaddleOCR.

### fix_paddleocr_bug.py
Patches PaddleOCR library bug (transpose_weight_keys error). Run once after installation.

## Configuration

### requirements.txt
Python package dependencies.

### setup.bat
Windows setup script (installs dependencies).

## Directories

### data/dummy/
Sample PDF files for testing.

### output/
Extracted CSV tables and text files.

### venv/
Python virtual environment.
