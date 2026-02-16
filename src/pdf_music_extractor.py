#!/usr/bin/env python3
"""
PDF Music Extractor Module

This module provides functionality to extract musical notation from PDF files
using pdfplumber. It focuses on extracting staff lines, notes, and other musical elements.
"""

import pdfplumber
import re
from typing import Dict, List, Tuple, Optional
from pathlib import Path


class PDFMusicExtractor:
    """Extract musical notation from PDF files."""
    
    def __init__(self):
        self.staff_lines = []
        self.notes = []
        self.rests = []
        self.clefs = []
        self.time_signatures = []
        self.key_signatures = []
        
    def extract_music_from_pdf(self, pdf_path: str) -> Dict:
        """Extract musical notation from a PDF file."""
        print(f"Extracting music from: {pdf_path}")
        
        # Normalize path separators
        pdf_path = pdf_path.replace('\\', '/')
        
        results = {
            'staff_lines': [],
            'notes': [],
            'rests': [],
            'clefs': [],
            'time_signatures': [],
            'key_signatures': [],
            'extracted_text': '',
            'page_info': []
        }
        
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page_num, page in enumerate(pdf.pages):
                    page_data = self._analyze_page(page, page_num)
                    results['page_info'].append(page_data)
                    
                    # Combine results from all pages
                    results['staff_lines'].extend(page_data['staff_lines'])
                    results['notes'].extend(page_data['notes'])
                    results['rests'].extend(page_data['rests'])
                    results['clefs'].extend(page_data['clefs'])
                    results['time_signatures'].extend(page_data['time_signatures'])
                    results['key_signatures'].extend(page_data['key_signatures'])
                    
                    if page_data['extracted_text']:
                        results['extracted_text'] += page_data['extracted_text'] + "\n"
                        
        except Exception as e:
            print(f"Error extracting from PDF: {e}")
            return results
        
        return results
    
    def _analyze_page(self, page, page_num: int) -> Dict:
        """Analyze a single page for musical notation."""
        page_data = {
            'page_number': page_num + 1,
            'staff_lines': [],
            'notes': [],
            'rests': [],
            'clefs': [],
            'time_signatures': [],
            'key_signatures': [],
            'extracted_text': ''
        }
        
        # Extract text
        page_data['extracted_text'] = page.extract_text() or ""
        
        # Extract vector objects
        lines = page.lines
        curves = page.curves
        chars = page.chars
        
        # Extract staff lines
        page_data['staff_lines'] = self._extract_staff_lines(lines)
        
        # Extract notes and rests
        page_data['notes'], page_data['rests'] = self._extract_notes_and_rests(chars, page_data['staff_lines'])
        
        # Extract clefs, time signatures, and key signatures from text
        page_data['clefs'] = self._extract_clefs(page_data['extracted_text'])
        page_data['time_signatures'] = self._extract_time_signatures(page_data['extracted_text'])
        page_data['key_signatures'] = self._extract_key_signatures(page_data['extracted_text'])
        
        return page_data
    
    def _extract_staff_lines(self, lines: List[Dict]) -> List[Dict]:
        """Extract staff lines from vector lines."""
        staff_lines = []
        
        # Filter horizontal lines (staff lines are typically horizontal)
        horizontal_lines = []
        for line in lines:
            # Check if line is nearly horizontal
            if abs(line['top'] - line['bottom']) < 2:
                horizontal_lines.append({
                    'x0': line['x0'],
                    'x1': line['x1'],
                    'y': (line['top'] + line['bottom']) / 2,
                    'width': line['width'],
                    'height': line['height']
                })
        
        # Sort by y position
        horizontal_lines.sort(key=lambda x: x['y'])
        
        # Group lines into staffs
        staffs = []
        current_staff = []
        
        for line in horizontal_lines:
            if not current_staff:
                current_staff.append(line)
            else:
                # Check if this line is close to the previous one
                prev_line = current_staff[-1]
                spacing = line['y'] - prev_line['y']
                
                if spacing < 15:  # Staff lines are typically close together
                    current_staff.append(line)
                else:
                    # Start a new staff if we have enough lines
                    if len(current_staff) >= 5:  # At least 5 lines for a staff
                        staffs.append(current_staff)
                    current_staff = [line]
        
        # Don't forget the last staff
        if len(current_staff) >= 5:
            staffs.append(current_staff)
        
        # Convert staffs to line format
        for staff in staffs:
            for line in staff:
                staff_lines.append({
                    'x0': line['x0'],
                    'x1': line['x1'],
                    'y': line['y'],
                    'width': line['width'],
                    'height': line['height']
                })
        
        return staff_lines
    
    def _extract_notes_and_rests(self, chars: List[Dict], staff_lines: List[Dict]) -> Tuple[List[Dict], List[Dict]]:
        """Extract notes and rests from characters."""
        notes = []
        rests = []
        
        # Filter characters that might be musical symbols
        musical_chars = []
        for char in chars:
            # Look for characters that might represent notes or rests
            # This is a simplified approach - real implementation would need more sophisticated detection
            if char['height'] < 30 and char['width'] < 30:
                musical_chars.append(char)
        
        # For now, just return empty lists
        # In a real implementation, you would analyze the character shapes,
        # positions relative to staff lines, and other features to identify
        # notes and rests
        
        return notes, rests
    
    def _extract_clefs(self, text: str) -> List[str]:
        """Extract clef information from text."""
        clefs = []
        
        # Look for clef patterns in text
        clef_patterns = [
            r'(treble|bass|alto|tenor)\s*clef',
            r'(G|F|C)\s*clef',
            r'clef\s*(treble|bass|alto|tenor)',
        ]
        
        for pattern in clef_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            clefs.extend(matches)
        
        return clefs
    
    def _extract_time_signatures(self, text: str) -> List[str]:
        """Extract time signatures from text."""
        time_signatures = []
        
        # Look for time signature patterns
        time_patterns = [
            r'(\d+/\d+)',  # e.g., 4/4, 3/4, 6/8
            r'(\d+)\s*/\s*(\d+)',  # with spaces
            r'(common|cut)\s*time',  # Common time, Cut time
        ]
        
        for pattern in time_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if isinstance(match, tuple):
                    if len(match) == 2:
                        time_signatures.append(f"{match[0]}/{match[1]}")
                    else:
                        time_signatures.extend(match)
                else:
                    time_signatures.append(match)
        
        return time_signatures
    
    def _extract_key_signatures(self, text: str) -> List[str]:
        """Extract key signatures from text."""
        key_signatures = []
        
        # Look for key signature patterns
        key_patterns = [
            r'(C|G|D|A|E|B|F#|C#|F|Bb|Eb|Ab|Db|Gb|Cb)\s*(major|minor|maj|min|M|m)?',
            r'(C|G|D|A|E|B|F#|C#|F|Bb|Eb|Ab|Db|Gb|Cb)(m|M)?',
        ]
        
        for pattern in key_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if isinstance(match, tuple):
                    key = match[0].upper()
                    mode = match[1] if match[1] else ""
                    if mode.lower() in ['m', 'minor']:
                        key_signatures.append(f"{key}m")
                    else:
                        key_signatures.append(key)
                else:
                    key_signatures.append(match.upper())
        
        return key_signatures


def main():
    """Main function to demonstrate PDF music extraction."""
    extractor = PDFMusicExtractor()
    
    # Find PDF files in samples directory
    samples_dir = "samples"
    pdf_files = []
    
    if Path(samples_dir).exists():
        for file in Path(samples_dir).iterdir():
            if file.suffix.lower() == '.pdf':
                pdf_files.append(str(file))
    
    if not pdf_files:
        print("No PDF files found in samples directory.")
        return
    
    # Extract from first PDF file found
    pdf_path = pdf_files[0]
    print(f"Extracting music from {pdf_path}...")
    
    # Extract music
    results = extractor.extract_music_from_pdf(pdf_path)
    
    print(f"Extraction complete!")
    print(f"Pages processed: {len(results['page_info'])}")
    print(f"Staff lines detected: {len(results['staff_lines'])}")
    print(f"Notes detected: {len(results['notes'])}")
    print(f"Rests detected: {len(results['rests'])}")
    print(f"Clefs detected: {results['clefs']}")
    print(f"Time signatures detected: {results['time_signatures']}")
    print(f"Key signatures detected: {results['key_signatures']}")
    
    if results['extracted_text']:
        print("\nExtracted text:")
        print("=" * 50)
        print(results['extracted_text'][:500] + "..." if len(results['extracted_text']) > 500 else results['extracted_text'])
        print("=" * 50)


if __name__ == "__main__":
    main()