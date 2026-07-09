#!/usr/bin/env python3
"""
Convert PDF pages to PNG images for visual review.
Uses PyMuPDF (fitz) to render pages at 150 DPI.
"""

import os
import sys

try:
    import fitz  # PyMuPDF
except ImportError:
    print("Installing PyMuPDF...")
    os.system("pip install pymupdf")
    import fitz

def convert_pdf_to_png(pdf_path, output_dir, dpi=150):
    """Convert each page of a PDF to PNG image."""
    os.makedirs(output_dir, exist_ok=True)
    
    # Open the PDF
    doc = fitz.open(pdf_path)
    print(f"PDF has {doc.page_count} pages")
    
    # Calculate zoom factor for DPI
    # 72 DPI is the base, so zoom = dpi / 72
    zoom = dpi / 72
    mat = fitz.Matrix(zoom, zoom)
    
    page_paths = []
    for page_num in range(doc.page_count):
        page = doc[page_num]
        
        # Render page to pixmap
        pix = page.get_pixmap(matrix=mat)
        
        # Save as PNG
        output_path = os.path.join(output_dir, f"page_{page_num + 1:02d}.png")
        pix.save(output_path)
        page_paths.append(output_path)
        print(f"Saved page {page_num + 1} to {output_path}")
    
    doc.close()
    return page_paths

if __name__ == "__main__":
    pdf_path = "/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/paper.pdf"
    output_dir = "/ai-inventor/aii_data/users/admin/runs/run_QCM8yilmghRH/4_gen_paper_repo/_4_assemble_paper/paper/workspace/page_images"
    
    print(f"Converting {pdf_path} to PNG images...")
    page_paths = convert_pdf_to_png(pdf_path, output_dir, dpi=150)
    print(f"\nConversion complete. {len(page_paths)} pages converted.")
    print(f"Output directory: {output_dir}")
