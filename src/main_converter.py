#!/usr/bin/env python3
"""
Main PDF to LilyPond Converter

This is the main entry point for converting PDF music scores to LilyPond format.
It orchestrates the entire conversion process.
"""

import os
import sys
from pathlib import Path
from typing import Optional
from pdf_music_extractor import PDFMusicExtractor
from lilypond_generator import LilyPondGenerator


class PDFToLilyPondConverter:
    """Main converter class that orchestrates the PDF to LilyPond conversion."""
    
    def __init__(self):
        self.extractor = PDFMusicExtractor()
        self.generator = LilyPondGenerator()
        
    def convert_pdf_to_lilypond(self, pdf_path: str, output_path: Optional[str] = None) -> str:
        """Convert a PDF file to LilyPond format."""
        print(f"Converting {pdf_path} to LilyPond format...")
        
        # Step 1: Extract musical notation from PDF
        print("Step 1: Extracting musical notation from PDF...")
        extraction_results = self.extractor.extract_music_from_pdf(pdf_path)
        
        if not extraction_results:
            print("Error: Failed to extract music from PDF")
            return ""
        
        print(f"✓ Extracted data from {len(extraction_results['page_info'])} pages")
        print(f"✓ Detected {len(extraction_results['staff_lines'])} staff lines")
        print(f"✓ Detected {len(extraction_results['notes'])} notes")
        print(f"✓ Detected {len(extraction_results['rests'])} rests")
        
        # Step 2: Parse extracted text for metadata
        print("\nStep 2: Parsing extracted text for metadata...")
        metadata = self.generator.parse_extracted_text(extraction_results['extracted_text'])
        
        print(f"✓ Title: {metadata['title']}")
        print(f"✓ Composer: {metadata['composer']}")
        print(f"✓ Key Signature: {metadata['key_signature']}")
        print(f"✓ Time Signature: {metadata['time_signature']}")
        print(f"✓ Tempo: {metadata['tempo']}")
        
        # Step 3: Generate LilyPond file
        print("\nStep 3: Generating LilyPond file...")
        
        # If we have extracted notes, use them; otherwise use parsed notes
        notes_data = extraction_results['notes'] if extraction_results['notes'] else metadata['notes']
        
        # Ensure output path is inside the `output/` directory and parent exists
        if output_path:
            outp = Path(output_path)
            # If a bare filename was provided, place it in the output directory
            if outp.parent == Path('.'):
                outp = Path('output') / outp.name
        else:
            outp = Path('output') / f"{Path(pdf_path).stem}.ly"

        outp.parent.mkdir(parents=True, exist_ok=True)
        output_path = str(outp)

        lilypond_content = self.generator.generate_lilypond_file(
            title=metadata['title'] or "Converted Score",
            composer=metadata['composer'] or "PDF to LilyPond Converter",
            arranger="Automated Conversion",
            key_signature=metadata['key_signature'],
            time_signature=metadata['time_signature'],
            tempo=metadata['tempo'],
            notes_data=notes_data,
            output_path=output_path
        )
        
        print("✓ LilyPond file generated successfully!")
        
        return lilypond_content
    
    def batch_convert(self, input_dir: str, output_dir: str):
        """Convert all PDF files in a directory to LilyPond format."""
        input_path = Path(input_dir)
        output_path = Path(output_dir)
        
        if not input_path.exists():
            print(f"Error: Input directory {input_dir} does not exist")
            return
        
        # Create output directory if it doesn't exist
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Find all PDF files
        pdf_files = list(input_path.glob("*.pdf"))
        
        if not pdf_files:
            print(f"No PDF files found in {input_dir}")
            return
        
        print(f"Found {len(pdf_files)} PDF files to convert")
        
        # Convert each PDF file
        for pdf_file in pdf_files:
            print(f"\n{'='*50}")
            print(f"Converting: {pdf_file.name}")
            print(f"{'='*50}")
            
            # Generate output filename
            base_name = pdf_file.stem
            output_file = output_path / f"{base_name}.ly"
            
            try:
                # Convert the file
                self.convert_pdf_to_lilypond(str(pdf_file), str(output_file))
                print(f"✓ Successfully converted {pdf_file.name}")
            except Exception as e:
                print(f"✗ Error converting {pdf_file.name}: {e}")
                continue


def main():
    """Main function to demonstrate the converter."""
    converter = PDFToLilyPondConverter()
    
    # Find PDF files in samples directory
    samples_dir = "samples"
    output_dir = "output"

    samples_path = Path(samples_dir)
    if not samples_path.exists():
        print(f"Error: {samples_dir} directory not found")
        return

    # Ensure output directory exists
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    # Find PDF files
    pdf_files = list(samples_path.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDF files found in {samples_dir}")
        return

    # Convert first PDF file
    pdf_path = str(pdf_files[0])
    output_path = str(Path(output_dir) / f"{Path(pdf_path).stem}.ly")

    print(f"Converting {pdf_path} to {output_path}")

    # Convert the file
    lilypond_content = converter.convert_pdf_to_lilypond(pdf_path, output_path)
    
    if lilypond_content:
        print("\nConversion completed successfully!")
        print(f"Output file: {output_path}")
        
        print("\nGenerated LilyPond content preview:")
        print("=" * 50)
        # Show first 500 characters
        preview = lilypond_content[:500]
        if len(lilypond_content) > 500:
            preview += "..."
        print(preview)
        print("=" * 50)
    else:
        print("Conversion failed!")


if __name__ == "__main__":
    main()