# Circular Chatbot OCR Process

A Python-based OCR (Optical Character Recognition) system specifically designed for extracting tables and text from SLT circular documents using PaddleOCR. This project is part of the SLT Circular Chatbot initiative to digitize and process company circulars.

## 📋 Overview

This tool automates the extraction of structured data from PDF circulars, converting tables and text into machine-readable formats. It uses PaddleOCR for robust text detection and recognition, with special handling for table structures commonly found in corporate circulars.

## ✨ Features

- **Table Extraction**: Automatically detects and extracts tables from PDF documents
- **Spatial Column Sorting**: Columns automatically sorted by physical position (left-to-right)
- **Text Extraction**: Extracts text paragraphs while maintaining structure
- **Automatic Type Detection**: CSV columns intelligently typed as int/float/string
- **Merged Cell Handling**: Smart forward-fill for table headers and merged cells
- **Multi-page Support**: Processes multiple pages from a single PDF
- **Batch Processing**: Can process multiple PDF files from a directory

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- Windows/Linux/MacOS
- Poppler utils (for PDF processing)

### Step 1: Clone the Repository

```bash
git clone https://github.com/Bumal-Sathsara/Circular-Chatbot-OCR-Process.git
cd Circular-Chatbot-OCR-Process
```

### Step 2: Install Dependencies

**Windows:**
```bash
setup.bat
```

**Linux/MacOS:**
```bash
pip install -r requirements.txt
```

### Step 3: Install Poppler (Required for PDF processing)

**Windows:**
- Download Poppler from [GitHub Releases](https://github.com/oschwartz10612/poppler-windows/releases)
- Extract and add to PATH environment variable

**Linux:**
```bash
sudo apt-get install poppler-utils
```

**MacOS:**
```bash
brew install poppler
```

## 📖 Usage

### Extract Tables and Text

```bash
python main.py
```

This will:
- Process PDF files from the `./data/dummy/` directory
- Extract tables with spatially-sorted columns (left-to-right order)
- Extract text content from each page
- Save outputs to `./output/` directory

### Extract Text Only

```bash
python textocr.py
```

Extracts text paragraphs from PDF documents.

### Extract Tables Only

```bash
python tableocr.py
```

Extracts only table structures from PDF documents.

### Save to JSON Format

```bash
python saveToJson.py
```

Converts extracted data to JSON format for easy integration with chatbot systems.

## 📂 Project Structure

```
paddle_ocr_project/
├── main.py                  # Main script for processing PDFs
├── tableocr.py             # Table extraction module
├── textocr.py              # Text extraction module
├── saveToJson.py           # JSON conversion utility
├── requirements.txt        # Python dependencies
├── setup.bat               # Windows setup script
├── data/
│   └── dummy/              # Input PDF files
├── output/                 # Extracted results
│   ├── page_N_table_N.csv # Extracted tables
│   └── page_N_text.txt    # Extracted text
└── README.md              # This file
```

## 📤 Output Format

### Tables
- **Format**: CSV files
- **Naming**: `page_N_table_N.csv` (where N is the page number)
- **Features**: Proper column ordering, type detection, merged cell handling

### Text
- **Format**: Plain text files
- **Naming**: `page_N_text.txt`
- **Content**: Paragraph-formatted text preserving document structure

### JSON
- **Format**: JSON files
- **Content**: Combined tables and text in structured format
- **Use Case**: Easy integration with chatbot NLP pipelines

## 🔧 Configuration

Edit the following variables in `main.py` to customize:

```python
INPUT_DIR = "./data/dummy/"    # PDF input directory
OUTPUT_DIR = "./output/"       # Output directory
LANG = 'en'                    # OCR language (en, si, ta)
```

## 🛠️ Dependencies

- **PaddleOCR**: OCR engine for text detection and recognition
- **pdf2image**: PDF to image conversion
- **OpenCV**: Image processing
- **Pandas**: Data manipulation and CSV handling
- **NumPy**: Numerical operations
- **Pillow**: Image handling

See `requirements.txt` for complete list and versions.

## ⚠️ Notes

- **PaddleOCR Conflicts**: Table and text extraction use different PaddleOCR configurations. Run them separately if issues occur.
- **Memory Usage**: Large PDFs may require significant RAM for processing
- **PDF Quality**: OCR accuracy depends on the quality of input PDFs

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is part of the SLT Internship program.

## 👥 Authors

- **Bumal Sathsara** - [@Bumal-Sathsara](https://github.com/Bumal-Sathsara)

## 🙏 Acknowledgments

- SLT Internship Program
- PaddleOCR Team
- Contributors and Maintainers

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Project**: [Circular-Chatbot-OCR-Process](https://github.com/Bumal-Sathsara/Circular-Chatbot-OCR-Process)  
**Organization**: Sri Lanka Telecom (SLT)
