# PDF Watermark Tool

A Python script that adds text watermarks to PDF files using PyPDF2 and ReportLab.

## Features

- Add text watermarks to all pages of a PDF file
- Customizable watermark properties:
  - Font size
  - Opacity/transparency
  - Rotation angle
  - Position on page (center, corners, header, footer)
- Preserves original PDF quality and formatting
- Command-line interface for easy automation

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python pdf_watermark.py --input-pdf input.pdf --output-pdf output.pdf --watermark-text "WATERMARK TEXT"
```

### Advanced Usage with Options

```bash
python pdf_watermark.py --input-pdf input.pdf --output-pdf output.pdf --watermark-text "CONFIDENTIAL" --font-size 60 --opacity 0.5 --rotation 30 --position center
```

### Command Line Arguments

- `--input-pdf`: Path to the input PDF file (required)
- `--output-pdf`: Path to save the watermarked PDF file (required)
- `--watermark-text`: Text to use as watermark (required)
- `--font-size`: Font size for the watermark text (default: 50)
- `--opacity`: Opacity of the watermark, 0.0 to 1.0 (default: 0.3)
- `--rotation`: Rotation angle of the watermark text in degrees (default: 45)
- `--position`: Position of the watermark on the page (default: center)
  - Options: `center`, `footer`, `header`, `bottom-left`, `bottom-right`, `top-left`, `top-right`

## Examples

```bash
# Basic watermark
python pdf_watermark.py --input-pdf document.pdf --output-pdf watermarked_document.pdf --watermark-text "DRAFT"

# Large, semi-transparent watermark
python pdf_watermark.py --input-pdf report.pdf --output-pdf confidential_report.pdf --watermark-text "CONFIDENTIAL" --font-size 80 --opacity 0.4

# Horizontal watermark
python pdf_watermark.py --input-pdf file.pdf --output-pdf marked_file.pdf --watermark-text "SAMPLE" --rotation 0

# Footer watermark
python pdf_watermark.py --input-pdf original.pdf --output-pdf footer_marked.pdf --watermark-text "FOOTER TEXT" --position footer

# Bottom-right corner watermark (no rotation)
python pdf_watermark.py --input-pdf document.pdf --output-pdf corner_marked.pdf --watermark-text "CONFIDENTIAL" --position bottom-right --rotation 0

# Subtle watermark in top-left
python pdf_watermark.py --input-pdf original.pdf --output-pdf subtle.pdf --watermark-text "COPY" --font-size 30 --opacity 0.2 --position top-left
```

## Requirements

- Python 3.6+
- PyPDF2 3.0.1
- ReportLab 4.0.8

## Notes

- The script automatically creates output directories if they don't exist
- Watermarks are applied to all pages of the PDF
- The original PDF file is not modified
- Watermarks can be positioned at various locations on the page:
  - **center**: Middle of the page (default)
  - **footer**: Bottom center with margin
  - **header**: Top center with margin
  - **bottom-left**, **bottom-right**: Bottom corners with margin
  - **top-left**, **top-right**: Top corners with margin
- All arguments use double dashes (e.g., `--input-pdf`, `--watermark-text`)
