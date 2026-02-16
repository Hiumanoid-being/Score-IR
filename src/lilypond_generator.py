#!/usr/bin/env python3
"""
LilyPond Generator Module

This module generates LilyPond files from extracted musical notation data.
It creates properly formatted LilyPond syntax for music scores.
"""

import re
from typing import Dict, List, Tuple, Optional
from pathlib import Path


class LilyPondGenerator:
    """Generate LilyPond files from musical notation data."""
    
    def __init__(self):
        self.version = "2.24.0"
        
    def generate_lilypond_file(self, 
                              title: str,
                              composer: str,
                              arranger: str,
                              key_signature: str,
                              time_signature: str,
                              tempo: str,
                              notes_data: List[Dict],
                              output_path: Optional[str] = None) -> str:
        """Generate a complete LilyPond file."""
        
        # Generate header
        header = self._generate_header(title, composer, arranger)
        
        # Generate global settings
        global_settings = self._generate_global_settings(key_signature, time_signature, tempo)
        
        # Generate music content
        music_content = self._generate_music_content(notes_data)
        
        # Combine all parts
        lilypond_content = f"{header}\n{global_settings}\n{music_content}"
        
        # Save to file if output path provided
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(lilypond_content)
            print(f"LilyPond file saved to: {output_path}")
        
        return lilypond_content
    
    def _generate_header(self, title: str, composer: str, arranger: str) -> str:
        """Generate LilyPond file header."""
        header = f"""\\version "{self.version}"

\\header {{
  title = "{title}"
  composer = "{composer}"
  arranger = "{arranger}"
}}"""
        return header
    
    def _generate_global_settings(self, key_signature: str, time_signature: str, tempo: str) -> str:
        """Generate global settings for the score."""
        global_settings = f"""

global = {{
  \\key {key_signature} \\major
  \\time {time_signature}
  \\tempo {tempo}
}}"""
        return global_settings
    
    def _generate_music_content(self, notes_data: List[Dict]) -> str:
        """Generate the music content section."""
        
        # Sort notes by position
        sorted_notes = sorted(notes_data, key=lambda x: x.get('position', 0))
        
        # Generate notes string
        notes_string = ""
        for note in sorted_notes:
            pitch = note.get('pitch', 'c')
            duration = note.get('duration', '4')
            accidental = note.get('accidental', '')
            
            notes_string += f"  {accidental}{pitch}{duration} "
        
        music_content = f"""

\\relative c' {{
{notes_string}
}}

\\score {{
  \\new Staff {{
    \\clef treble
    \\global
    \\relative c' {{
{notes_string}
    }}
  }}
  \\layout {{ }}
  \\midi {{ }}
}}"""
        return music_content
    
    def parse_extracted_text(self, text: str) -> Dict:
        """Parse extracted text to find musical elements."""
        result = {
            'title': '',
            'composer': '',
            'key_signature': 'C',
            'time_signature': '4/4',
            'tempo': '4 = 120',
            'notes': []
        }
        
        # Extract title (first line that looks like a title)
        lines = text.strip().split('\n')
        if lines:
            # Look for lines that might be titles (all caps, not too long)
            for line in lines[:5]:  # Check first 5 lines
                if line.strip() and line.isupper() and len(line) < 50:
                    result['title'] = line.strip()
                    break
        
        # Extract composer
        composer_patterns = [
            r'arrange:\s*([^\n]+)',
            r'composer:\s*([^\n]+)',
            r'arr\.:\s*([^\n]+)',
        ]
        
        for pattern in composer_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                result['composer'] = match.group(1).strip()
                break
        
        # Extract key signature
        key_patterns = [
            r'(C|G|D|A|E|B|F#|C#|F|Bb|Eb|Ab|Db|Gb|Cb)\s*(major|minor|maj|min|M|m)?',
            r'(C|G|D|A|E|B|F#|C#|F|Bb|Eb|Ab|Db|Gb|Cb)(m|M)?',
        ]
        
        for pattern in key_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                key = match.group(1).upper()
                mode = match.group(2) if match.group(2) else ""
                if mode.lower() in ['m', 'minor']:
                    result['key_signature'] = f"{key}m"
                else:
                    result['key_signature'] = key
                break
        
        # Extract time signature
        time_patterns = [
            r'(\d+/\d+)',  # e.g., 4/4, 3/4, 6/8
            r'(\d+)\s*/\s*(\d+)',  # with spaces
        ]
        
        for pattern in time_patterns:
            match = re.search(pattern, text)
            if match:
                result['time_signature'] = match.group(1) if '/' in match.group(0) else f"{match.group(1)}/{match.group(2)}"
                break
        
        # Extract tempo
        tempo_patterns = [
            r'tempo\s*(\d+)\s*=\s*(\d+)',
            r'(\d+)\s*=\s*(\d+)',
        ]
        
        for pattern in tempo_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                result['tempo'] = f"{match.group(1)} = {match.group(2)}"
                break
        
        # Extract basic note patterns (simplified)
        # This is a very basic implementation
        note_patterns = [
            r'œ',  # Musical note symbol
            r'[a-gA-G][\'\"]*',  # Basic note letters
        ]
        
        for pattern in note_patterns:
            matches = re.findall(pattern, text)
            for match in matches[:20]:  # Limit to first 20 matches
                result['notes'].append({
                    'pitch': match.lower(),
                    'duration': '4',  # Default quarter note
                    'position': len(result['notes'])
                })
        
        return result


def main():
    """Main function to demonstrate LilyPond generation."""
    generator = LilyPondGenerator()
    
    # Sample musical data
    sample_notes = [
        {'pitch': 'c', 'duration': '4', 'accidental': '', 'position': 0},
        {'pitch': 'd', 'duration': '4', 'accidental': '', 'position': 1},
        {'pitch': 'e', 'duration': '4', 'accidental': '', 'position': 2},
        {'pitch': 'f', 'duration': '4', 'accidental': '', 'position': 3},
        {'pitch': 'g', 'duration': '4', 'accidental': '', 'position': 4},
        {'pitch': 'a', 'duration': '4', 'accidental': '', 'position': 5},
        {'pitch': 'b', 'duration': '4', 'accidental': '', 'position': 6},
        {'pitch': "c'", 'duration': '4', 'accidental': '', 'position': 7},
    ]
    
    # Generate LilyPond file
    lilypond_content = generator.generate_lilypond_file(
        title="Sample Score",
        composer="Sample Composer",
        arranger="Sample Arranger",
        key_signature="C",
        time_signature="4/4",
        tempo="4 = 120",
        notes_data=sample_notes,
        output_path="sample_score.ly"
    )
    
    print("Generated LilyPond content:")
    print("=" * 50)
    print(lilypond_content)
    print("=" * 50)


if __name__ == "__main__":
    main()