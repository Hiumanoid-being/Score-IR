# PDF to LilyPond Converter

A Python application that converts PDF music scores into LilyPond format (.ly files).

## Project Architecture

This project follows a modular architecture with clear separation of concerns. The conversion pipeline consists of four main components working together to transform PDF music scores into LilyPond notation.

### Core Components

1. **PDF Music Extractor** (`pdf_music_extractor.py`)
   - Advanced PDF parsing using pdfplumber and pypdfium2
   - Vector object analysis for staff line detection
   - Musical element extraction (notes, rests, clefs, time signatures, key signatures)
   - PDF visualization and debugging capabilities

2. **LilyPond Generator** (`lilypond_generator.py`)
   - Text parsing for musical metadata extraction
   - LilyPond syntax generation with proper formatting
   - Header creation (title, composer, arranger)
   - Global settings generation (key signature, time signature, tempo)
   - Music content generation with relative pitch notation

3. **Main Converter** (`main_converter.py`)
   - Orchestrates the entire conversion pipeline
   - Provides both single file and batch processing capabilities
   - Integrates all components into a unified workflow
   - Handles error management and validation

4. **Supporting Utilities**
   - `pdf_parser.py`: Basic PDF information extraction
   - `read_pdf.py`: PDF reading utilities and examples
   - `plot_debug.py`: Visualization and debugging with matplotlib

### Technical Implementation

The converter uses a multi-step approach:

1. **PDF Analysis**: Extracts text content and analyzes PDF structure using pdfplumber
2. **Music Element Detection**: Identifies staff lines, notes, rests, and other musical symbols through vector object analysis
3. **Metadata Parsing**: Extracts title, composer, key signature, time signature, and tempo from text content
4. **LilyPond Generation**: Creates properly formatted LilyPond files with headers, global settings, and music content
5. **Output Validation**: Ensures generated files are syntactically correct and complete

## Features

- **PDF Music Extraction**: Extracts staff lines, notes, rests, and other musical elements from PDF files using advanced vector object analysis
- **Text Analysis**: Parses extracted text to identify titles, composers, key signatures, time signatures, and tempo markings with regex-based pattern matching
- **LilyPond Generation**: Creates properly formatted LilyPond files with headers, global settings, and music content using relative pitch notation
- **Batch Processing**: Supports converting multiple PDF files at once with automated file discovery and processing
- **Error Handling**: Robust error handling and validation throughout the conversion process with comprehensive exception management
- **Debugging Tools**: Built-in visualization and debugging capabilities for PDF analysis and conversion validation
- **Modular Design**: Clean separation of concerns with independent, reusable components

## Project Structure

```
src/
├── pdf_parser.py              # Basic PDF information extraction
├── pdf_music_extractor.py     # Advanced music notation extraction
├── lilypond_generator.py      # LilyPond file generation
├── main_converter.py          # Main conversion orchestrator
├── read_pdf.py               # PDF reading utilities
└── plot_debug.py             # Visualization and debugging

samples/                       # Sample PDF files for testing
notebooks/                     # Jupyter notebooks for analysis
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Hiumanoid-being/Score-IR.git
cd Score-IR
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Conversion

```bash
python src/main_converter.py
```

This will convert the first PDF file found in the `samples/` directory.

### Batch Conversion

```python
from src.main_converter import PDFToLilyPondConverter

converter = PDFToLilyPondConverter()
converter.batch_convert("input_directory", "output_directory")
```

### Programmatic Usage

```python
from src.main_converter import PDFToLilyPondConverter

converter = PDFToLilyPondConverter()
lilypond_content = converter.convert_pdf_to_lilypond(
    "path/to/music.pdf", 
    "output/file.ly"
)
```

## Dependencies

- **pdfplumber==0.11.9**: PDF parsing and text extraction
- **matplotlib==3.10.8**: PDF visualization and debugging
- **numpy==2.4.2**: Numerical operations for music analysis
- **pypdfium2==5.4.0**: PDF rendering and vector object extraction
- **pdfminer.six==20251230**: Low-level PDF text extraction
- **pillow==12.1.1**: Image processing for PDF visualization
- **pathlib**: File path handling
- **re**: Regular expressions for text parsing
- **charset-normalizer==3.4.4**: Text encoding detection

## Example Output

The converter generates LilyPond files with the following structure:

```lilypond
\version "2.24.0"

\header {
  title = "Random Song"
  composer = "Random Composer"
  arranger = "Automated Conversion"
}

global = {
  \key D \major
  \time 4/4
  \tempo 4 = 120
}

\relative c' {
  d4 e4 f4 a4 a4 c4 a4 c4 a4 e4 c4 e4 c4 e4 a4 a4 g4 e4 e4 b4
}

\score {
  \new Staff {
    \clef treble
    \global
    \relative c' {
      d4 e4 f4 a4 a4 c4 a4 c4 a4 e4 c4 e4 c4 e4 a4 a4 g4 e4 e4 b4
    }
  }
  \layout { }
  \midi { }
}
```

## Current Limitations

- **Note Recognition**: Current implementation uses basic pattern matching for note detection. Advanced optical music recognition (OMR) with machine learning would significantly improve accuracy for complex notation.
- **Staff Line Detection**: Relies on simple geometric analysis of vector objects. More sophisticated algorithms could better handle curved staff lines, varying line thickness, and complex layouts.
- **Multi-staff Scores**: Limited support for piano scores and other multi-staff arrangements. Current implementation focuses primarily on single-staff melodies.
- **Rhythmic Complexity**: Basic support for note durations with limited handling of complex rhythms, tuplets, and syncopation.
- **PDF Quality Dependency**: Conversion accuracy heavily depends on PDF resolution, clarity, and formatting consistency.
- **Text Extraction Limitations**: Text parsing relies on regex patterns and may miss metadata in non-standard formats or complex layouts.
- **Clef and Key Signature Detection**: Basic detection algorithms may struggle with unusual clefs or complex key signatures.
- **Error Recovery**: Limited error recovery mechanisms for corrupted PDFs or severely degraded scans.
- **Performance**: Processing large PDF files or batch operations may be slow due to sequential processing and lack of optimization.
- **Layout Analysis**: Limited understanding of complex musical layouts, page turns, and multi-page score structures.

## Advanced Usage Examples

### Custom Configuration

```python
from src.main_converter import PDFToLilyPondConverter

# Create converter with custom settings
converter = PDFToLilyPondConverter(
    default_key="C major",         # Default key signature
    default_time_signature="4/4",  # Default time signature
    default_tempo=120              # Default tempo
)

# Convert with custom output filename
result = converter.convert_pdf_to_lilypond(
    "input/music.pdf",
    "output/my_song.ly"
)
```

### Batch Processing with Filtering

```python
from src.main_converter import PDFToLilyPondConverter
import os

converter = PDFToLilyPondConverter()

# Process only PDFs matching a pattern
input_dir = "input_scores/"
output_dir = "output_lilypond/"

pdf_files = [f for f in os.listdir(input_dir) if f.endswith('.pdf') and 'bach' in f.lower()]

for pdf_file in pdf_files:
    input_path = os.path.join(input_dir, pdf_file)
    output_path = os.path.join(output_dir, pdf_file.replace('.pdf', '.ly'))
    
    try:
        result = converter.convert_pdf_to_lilypond(input_path, output_path)
        print(f"Successfully converted: {pdf_file}")
    except Exception as e:
        print(f"Failed to convert {pdf_file}: {e}")
```

### Integration with Other Tools

```python
from src.main_converter import PDFToLilyPondConverter
from src.pdf_music_extractor import PDFMusicExtractor
from src.lilypond_generator import LilyPondGenerator

# Manual pipeline control
extractor = PDFMusicExtractor()
generator = LilyPondGenerator()

# Extract music data
music_data = extractor.extract_music_from_pdf("score.pdf")

# Generate LilyPond content
lilypond_content = generator.generate_lilypond_content(
    title="My Composition",
    composer="Unknown",
    key_signature="G major",
    time_signature="3/4",
    tempo=100,
    music_content="g4 a4 b4 c4"
)

# Save to file
with open("output.ly", "w") as f:
    f.write(lilypond_content)
```

### Debugging and Visualization

```python
from src.plot_debug import PDFVisualizer

# Create visualizer for debugging
visualizer = PDFVisualizer("debug_score.pdf")

# Plot staff lines detection
visualizer.plot_staff_lines()

# Plot note positions
visualizer.plot_notes()

# Save debug plots
visualizer.save_plots("debug_output/")
```

## Future Enhancements

- **Advanced Optical Music Recognition (OMR)**: Integration with deep learning models for improved note and symbol recognition
- **Multi-staff Score Support**: Enhanced algorithms for handling piano scores, orchestral scores, and other multi-staff arrangements
- **Improved Note Duration Detection**: Better handling of complex rhythms, dotted notes, ties, and slurs
- **Chord Recognition**: Automatic detection and generation of chord symbols and harmonies
- **Dynamic Markings and Articulations**: Recognition of dynamics (piano, forte), articulations (staccato, legato), and expression marks
- **Better Staff Line Detection**: Advanced algorithms for handling curved staff lines, varying line thickness, and complex layouts
- **Machine Learning Integration**: Training models on large datasets of music scores for improved accuracy and robustness
- **Real-time Processing**: Optimization for processing large collections of scores efficiently
- **Interactive Preview**: Web-based interface for previewing and editing converted scores before final generation
- **MIDI Output**: Additional export format for audio playback and further processing
- **Score Analysis**: Automatic analysis of musical structure, key changes, and form
- **Error Correction**: Intelligent correction of common conversion errors and inconsistencies

## Contributing

We welcome contributions to improve this PDF to LilyPond converter!

### Development Setup

1. Fork the repository and clone your fork
2. Create a feature branch with a descriptive name
3. Set up the development environment:
   ```bash
   git clone https://github.com/your-username/lilypad-music.git
   cd lilypad-music
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. Make your changes following the existing code style and architecture
5. Test your changes thoroughly with sample PDF files
6. Add documentation for new features or significant changes
7. Submit a pull request with a clear description of your changes

### Code Guidelines

- Follow the existing modular architecture and separation of concerns
- Maintain backward compatibility where possible
- Add comprehensive error handling and validation
- Include appropriate logging for debugging and monitoring
- Write clear, descriptive comments for complex algorithms
- Test with various PDF formats and musical notation styles

### Testing

When adding new features, please include:

- Unit tests for new functionality
- Integration tests for the complete conversion pipeline
- Test cases with various PDF formats and musical styles
- Performance benchmarks for computationally intensive operations

## License

This project is licensed under the GNU General Public License v3.0 - see the LICENSE file for details.

## Acknowledgments

- **pdfplumber**: For providing robust PDF parsing and text extraction capabilities
- **LilyPond**: For the powerful and flexible music notation format that inspired this project
- **Matplotlib**: For enabling PDF visualization and debugging tools
- **NumPy**: For numerical operations and array handling in music analysis
- **Open Source Community**: For the countless libraries and tools that make this project possible

### Academic References

This project builds upon research in the field of Optical Music Recognition (OMR) and PDF processing. Key influences include:

- **PDF Processing**: Techniques from pdfplumber and pypdfium2 for reliable PDF analysis
- **Music Information Retrieval**: Concepts from music notation analysis and pattern recognition
- **Document Analysis**: Methods for extracting structured information from unstructured documents