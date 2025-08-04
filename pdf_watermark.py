#!/usr/bin/env python3
"""
PDF Watermark Tool

This script adds text watermarks to PDF files using PyPDF2 and ReportLab.
It creates a watermark overlay and applies it to every page of the input PDF.
"""

import os
import sys
import argparse
from io import BytesIO
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import Color


def create_watermark(text, width=612, height=792, font_size=50, opacity=0.3, rotation=45, position='center', font_style='Helvetica-Bold', color='gray'):
    """
    Create a watermark PDF with the specified text.
    
    Args:
        text (str): The watermark text
        width (int): Width of the watermark page
        height (int): Height of the watermark page
        font_size (int): Font size for the watermark text
        opacity (float): Opacity of the watermark (0.0 to 1.0)
        rotation (int): Rotation angle of the watermark text
        position (str): Position of the watermark ('center', 'footer', 'header', 'bottom-left', 'bottom-right', 'top-left', 'top-right')
        font_style (str): Font style for the watermark text
        color (str): Color of the watermark text ('red', 'blue', 'green', 'black', 'gray', 'yellow', 'cyan', 'magenta')
    
    Returns:
        BytesIO: PDF watermark as a BytesIO object
    """
    # Create a BytesIO buffer to hold the watermark PDF
    watermark_buffer = BytesIO()
    
    # Create a canvas with the specified dimensions
    c = canvas.Canvas(watermark_buffer, pagesize=(width, height))
    
    # Set the font and color with opacity
    c.setFont(font_style, font_size)
    
    # Define color mapping
    color_map = {
        'red': (1.0, 0.0, 0.0),
        'blue': (0.0, 0.0, 1.0),
        'green': (0.0, 1.0, 0.0),
        'black': (0.0, 0.0, 0.0),
        'gray': (0.5, 0.5, 0.5),
        'yellow': (1.0, 1.0, 0.0),
        'cyan': (0.0, 1.0, 1.0),
        'magenta': (1.0, 0.0, 1.0),
        'white': (1.0, 1.0, 1.0)
    }
    
    # Get RGB values for the specified color, default to gray if not found
    rgb = color_map.get(color.lower(), (0.5, 0.5, 0.5))
    c.setFillColor(Color(rgb[0], rgb[1], rgb[2], alpha=opacity))
    
    # Save the current state
    c.saveState()
    
    # Calculate position based on the position parameter
    margin = 50  # Default margin from edges
    
    if position == 'center':
        x, y = width/2, height/2
    elif position == 'footer':
        x, y = width/2, margin
    elif position == 'header':
        x, y = width/2, height - margin
    elif position == 'bottom-left':
        x, y = margin, margin
    elif position == 'bottom-right':
        x, y = width - margin, margin
    elif position == 'top-left':
        x, y = margin, height - margin
    elif position == 'top-right':
        x, y = width - margin, height - margin
    else:
        # Default to center if invalid position
        x, y = width/2, height/2
    
    # Move to calculated position and rotate
    c.translate(x, y)
    c.rotate(rotation)
    
    # Draw the text centered
    text_width = c.stringWidth(text, font_style, font_size)
    c.drawString(-text_width/2, 0, text)
    
    # Restore the state and save
    c.restoreState()
    c.save()
    
    # Reset buffer position to beginning
    watermark_buffer.seek(0)
    return watermark_buffer


def add_watermark_to_pdf(input_path, output_path, watermark_text, font_size=50, opacity=0.3, rotation=45, position='center', font_style='Helvetica-Bold', color='gray'):
    """
    Add watermark to all pages of a PDF file.
    
    Args:
        input_path (str): Path to the input PDF file
        output_path (str): Path to save the watermarked PDF
        watermark_text (str): Text to use as watermark
        font_size (int): Font size for the watermark
        opacity (float): Opacity of the watermark (0.0 to 1.0)
        rotation (int): Rotation angle of the watermark text
        position (str): Position of the watermark ('center', 'footer', 'header', 'bottom-left', 'bottom-right', 'top-left', 'top-right')
        font_style (str): Font style for the watermark text
        color (str): Color of the watermark text
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Read the input PDF
        with open(input_path, 'rb') as file:
            pdf_reader = PdfReader(file)
            pdf_writer = PdfWriter()
            
            print(f"Processing {len(pdf_reader.pages)} pages...")
            
            # Process each page
            for page_num, page in enumerate(pdf_reader.pages, 1):
                print(f"Processing page {page_num}...")
                
                # Get page dimensions
                page_width = float(page.mediabox.width)
                page_height = float(page.mediabox.height)
                
                # Create watermark for this page size
                watermark_buffer = create_watermark(
                    watermark_text, 
                    width=page_width, 
                    height=page_height,
                    font_size=font_size,
                    opacity=opacity,
                    rotation=rotation,
                    position=position,
                    font_style=font_style,
                    color=color
                )
                
                # Read the watermark PDF
                watermark_reader = PdfReader(watermark_buffer)
                watermark_page = watermark_reader.pages[0]
                
                # Merge the watermark with the original page
                page.merge_page(watermark_page)
                pdf_writer.add_page(page)
            
            # Write the output PDF
            with open(output_path, 'wb') as output_file:
                pdf_writer.write(output_file)
                
        print(f"Watermarked PDF saved to: {output_path}")
        return True
        
    except Exception as e:
        print(f"Error processing PDF: {str(e)}")
        return False


def main():
    """Main function to handle command line arguments and execute watermarking."""
    parser = argparse.ArgumentParser(
        description="Add text watermark to PDF files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python pdf_watermark.py input.pdf output.pdf --watermark-text "CONFIDENTIAL"
  python pdf_watermark.py input.pdf output.pdf --watermark-text "DRAFT" --font-size 60 --opacity 0.5
  python pdf_watermark.py input.pdf output.pdf --watermark-text "SAMPLE" --rotation 30 --color red
  python pdf_watermark.py input.pdf output.pdf --watermark-text "FOOTER TEXT" --position footer --color blue
  python pdf_watermark.py input.pdf output.pdf --watermark-text "CONFIDENTIAL" --position bottom-right --rotation 0 --color black
  python pdf_watermark.py input.pdf output.pdf --watermark-text "ELEGANT" --font-style Times-Bold --opacity 0.4 --color green
        """
    )
    
    parser.add_argument('input_pdf', help='Path to the input PDF file')
    parser.add_argument('output_pdf', help='Path to save the watermarked PDF file')
    parser.add_argument('--watermark-text', required=True, type=str, help='Text to use as watermark')
    parser.add_argument('--font-size', type=int, default=50, 
                       help='Font size for the watermark text (default: 50)')
    parser.add_argument('--opacity', type=float, default=0.3,
                       help='Opacity of the watermark, 0.0 to 1.0 (default: 0.3)')
    parser.add_argument('--rotation', type=int, default=45,
                       help='Rotation angle of the watermark text in degrees (default: 45)')
    parser.add_argument('--position', type=str, default='center',
                       choices=['center', 'footer', 'header', 'bottom-left', 'bottom-right', 'top-left', 'top-right'],
                       help='Position of the watermark on the page (default: center)')
    parser.add_argument('--font-style', type=str, default='Helvetica',
                       choices=['Helvetica', 'Helvetica-Bold', 'Helvetica-Oblique', 'Helvetica-BoldOblique',
                               'Times-Roman', 'Times-Bold', 'Times-Italic', 'Times-BoldItalic',
                               'Courier', 'Courier-Bold', 'Courier-Oblique', 'Courier-BoldOblique'],
                       help='Font style for the watermark text (default: Helvetica)')
    parser.add_argument('--color', type=str, default='gray',
                       choices=['red', 'blue', 'green', 'black', 'gray', 'yellow', 'cyan', 'magenta', 'white'],
                       help='Color of the watermark text (default: gray)')
    
    args = parser.parse_args()
    
    # Validate input file exists
    if not os.path.exists(args.input_pdf):
        print(f"Error: Input file '{args.input_pdf}' does not exist.")
        sys.exit(1)
    
    # Validate input file is a PDF
    if not args.input_pdf.lower().endswith('.pdf'):
        print(f"Error: Input file '{args.input_pdf}' is not a PDF file.")
        sys.exit(1)
    
    # Validate opacity range
    if not 0.0 <= args.opacity <= 1.0:
        print("Error: Opacity must be between 0.0 and 1.0")
        sys.exit(1)
    
    # Create output directory if it doesn't exist
    output_dir = os.path.dirname(args.output_pdf)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    print(f"Input PDF: {args.input_pdf}")
    print(f"Output PDF: {args.output_pdf}")
    print(f"Watermark Text: {args.watermark_text}")
    print(f"Font Size: {args.font_size}")
    print(f"Opacity: {args.opacity}")
    print(f"Rotation: {args.rotation}°")
    print(f"Position: {args.position}")
    print("-" * 50)
    
    # Add watermark to PDF
    success = add_watermark_to_pdf(
        args.input_pdf,
        args.output_pdf,
        args.watermark_text,
        font_size=args.font_size,
        opacity=args.opacity,
        rotation=args.rotation,
        position=args.position,
        font_style=args.font_style,
        color=args.color
    )
    
    if success:
        print("✓ Watermarking completed successfully!")
        sys.exit(0)
    else:
        print("✗ Watermarking failed!")
        sys.exit(1)


if __name__ == "__main__":
    main()
