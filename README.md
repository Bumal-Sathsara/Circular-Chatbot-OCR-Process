# PDF Table & Text Extraction

## Usage

### Extract Tables
```bash
python main.py
```
Extracts tables with spatially-sorted columns (left-to-right order).

### Extract Text
```bash
python extract_text_only.py
```
Extracts text paragraphs from PDF.

**Note:** Run separately due to PaddleOCR library conflicts.

## Output

Files saved in `./output/`:
- `page_N_table_N.csv` - Tables with correct column order
- `page_N_text.txt` - Text paragraphs

## Features

- **Spatial Column Sorting**: Columns automatically sorted by physical position
- **Automatic Type Detection**: CSV columns typed as int/float/string
- **Merged Cell Handling**: Forward-fill for table headers
