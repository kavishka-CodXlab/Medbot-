#!/usr/bin/env python3
"""
Enhanced PDF Medical Data Extractor and Structurer
Advanced data extraction with improved error handling and validation
"""

import fitz  # PyMuPDF
import re
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict
from abc import ABC, abstractmethod
import spacy
from sentence_transformers import SentenceTransformer
import numpy as np
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import time

# Configure logging with better formatting
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('medical_extraction.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

@dataclass
class MedicalEntry:
    """Structured medical entry data with validation"""
    topic: str
    definition: str
    description: str
    causes_and_symptoms: str
    diagnosis: str
    treatment: str
    prognosis: str
    prevention: str
    page_number: int
    source: str
    entry_id: str
    metadata: Dict[str, Any]
    confidence_score: float
    
    def __post_init__(self):
        """Validate entry data after initialization"""
        if not self.topic or len(self.topic.strip()) < 3:
            raise ValueError("Topic must be at least 3 characters long")
        
        if not any([self.definition, self.description, self.causes_and_symptoms]):
            raise ValueError("Entry must have at least one meaningful section")
        
        # Generate entry ID if not provided
        if not self.entry_id:
            self.entry_id = self._generate_entry_id()
    
    def _generate_entry_id(self) -> str:
        """Generate unique entry ID based on content"""
        content = f"{self.topic}{self.definition}{self.description}"
        return hashlib.md5(content.encode()).hexdigest()[:12]

class TextProcessor(ABC):
    """Abstract base class for text processing strategies"""
    
    @abstractmethod
    def process_text(self, text: str) -> str:
        """Process and clean text"""
        pass

class MedicalTextProcessor(TextProcessor):
    """Specialized text processor for medical content"""
    
    def __init__(self):
        self.medical_patterns = {
            'headers': [
                r'GALE ENCYCLOPEDIA OF MEDICINE.*?\n',
                r'VOLUME \d+.*?\n',
                r'PAGE \d+.*?\n'
            ],
            'footers': [
                r'[IVX]+$',
                r'\b\d+\b(?=\s*$)',
                r'©.*?\n'
            ],
            'noise': [
                r'\n\s*\n\s*\n+',  # Multiple empty lines
                r'^\s*[A-Z\s]+\s*$',  # All caps lines
                r'[^\w\s\.\,\;\:\!\?\-\(\)]'  # Special characters
            ]
        }
    
    def process_text(self, text: str) -> str:
        """Process medical text with multiple cleaning strategies"""
        cleaned_text = text
        
        # Remove headers and footers
        for pattern in self.medical_patterns['headers'] + self.medical_patterns['footers']:
            cleaned_text = re.sub(pattern, '', cleaned_text, flags=re.IGNORECASE | re.MULTILINE)
        
        # Remove noise patterns
        for pattern in self.medical_patterns['noise']:
            cleaned_text = re.sub(pattern, '', cleaned_text, flags=re.MULTILINE)
        
        # Normalize whitespace
        cleaned_text = re.sub(r'\s+', ' ', cleaned_text)
        cleaned_text = re.sub(r'\n\s*\n', '\n\n', cleaned_text)
        
        return cleaned_text.strip()

class MedicalEntryParser:
    """Advanced parser for medical entries with multiple strategies"""
    
    def __init__(self):
        self.section_patterns = {
            'definition': [
                r'definition[:\s]+([^A-Z\n]+?)(?=\n[A-Z]|$)',
                r'defined\s+as[:\s]+([^A-Z\n]+?)(?=\n[A-Z]|$)',
                r'refers\s+to[:\s]+([^A-Z\n]+?)(?=\n[A-Z]|$)'
            ],
            'causes': [
                r'causes?[:\s]+([^A-Z\n]+?)(?=diagnosis|treatment|prognosis|$)',
                r'caused\s+by[:\s]+([^A-Z\n]+?)(?=\n[A-Z]|$)'
            ],
            'symptoms': [
                r'symptoms?[:\s]+([^A-Z\n]+?)(?=diagnosis|treatment|prognosis|$)',
                r'signs?[:\s]+([^A-Z\n]+?)(?=\n[A-Z]|$)'
            ],
            'diagnosis': [
                r'diagnosis[:\s]+([^A-Z\n]+?)(?=treatment|prognosis|prevention|$)',
                r'diagnosed\s+by[:\s]+([^A-Z\n]+?)(?=\n[A-Z]|$)'
            ],
            'treatment': [
                r'treatment[:\s]+([^A-Z\n]+?)(?=prognosis|prevention|$)',
                r'treatments?[:\s]+([^A-Z\n]+?)(?=\n[A-Z]|$)'
            ],
            'prognosis': [
                r'prognosis[:\s]+([^A-Z\n]+?)(?=prevention|$)',
                r'outcome[:\s]+([^A-Z\n]+?)(?=\n[A-Z]|$)'
            ],
            'prevention': [
                r'prevention[:\s]+([^A-Z\n]+?)(?=\n[A-Z]|$)',
                r'prevent[:\s]+([^A-Z\n]+?)(?=\n[A-Z]|$)'
            ]
        }
    
    def parse_entry(self, text: str, page_num: int) -> Optional[MedicalEntry]:
        """Parse medical entry with enhanced error handling"""
        try:
            # Extract topic using multiple strategies
            topic = self._extract_topic(text)
            if not topic:
                return None
            
            # Extract sections
            sections = self._extract_sections(text)
            
            # Calculate confidence score
            confidence = self._calculate_confidence(sections, text)
            
            # Create entry
            entry = MedicalEntry(
                topic=topic,
                definition=sections.get('definition', ''),
                description=sections.get('description', ''),
                causes_and_symptoms=self._combine_causes_symptoms(sections),
                diagnosis=sections.get('diagnosis', ''),
                treatment=sections.get('treatment', ''),
                prognosis=sections.get('prognosis', ''),
                prevention=sections.get('prevention', ''),
                page_number=page_num,
                source='Gale Encyclopedia of Medicine',
                entry_id='',
                metadata={
                    'sections_found': list(sections.keys()),
                    'text_length': len(text),
                    'parsing_method': 'pattern_based',
                    'extraction_timestamp': time.time()
                },
                confidence_score=confidence
            )
            
            return entry
            
        except Exception as e:
            logger.warning(f"Failed to parse entry on page {page_num}: {e}")
            return None
    
    def _extract_topic(self, text: str) -> Optional[str]:
        """Extract topic using multiple strategies"""
        lines = text.split('\n')
        
        # Strategy 1: Look for disease names in first few lines
        for i in range(min(3, len(lines))):
            line = lines[i].strip()
            if self._is_medical_topic(line):
                return line[:100]  # Limit length
        
        # Strategy 2: Look for definition patterns
        for pattern in self.section_patterns['definition']:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                # Extract topic from context
                context = text[:match.start()]
                lines = context.split('\n')
                for line in reversed(lines):
                    if self._is_medical_topic(line):
                        return line.strip()[:100]
        
        return None
    
    def _is_medical_topic(self, text: str) -> bool:
        """Check if text represents a medical topic"""
        if not text or len(text.strip()) < 3:
            return False
        
        # Medical topic indicators
        medical_indicators = [
            'disease', 'syndrome', 'condition', 'infection', 'cancer',
            'tumor', 'disorder', 'illness', 'malady', 'affliction'
        ]
        
        text_lower = text.lower()
        return any(indicator in text_lower for indicator in medical_indicators)
    
    def _extract_sections(self, text: str) -> Dict[str, str]:
        """Extract all sections from medical text"""
        sections = {}
        
        for section_name, patterns in self.section_patterns.items():
            for pattern in patterns:
                match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
                if match:
                    sections[section_name] = match.group(1).strip()
                    break
        
        return sections
    
    def _combine_causes_symptoms(self, sections: Dict[str, str]) -> str:
        """Combine causes and symptoms into one field"""
        causes = sections.get('causes', '')
        symptoms = sections.get('symptoms', '')
        
        if causes and symptoms:
            return f"Causes: {causes}\nSymptoms: {symptoms}"
        elif causes:
            return f"Causes: {causes}"
        elif symptoms:
            return f"Symptoms: {symptoms}"
        else:
            return ""
    
    def _calculate_confidence(self, sections: Dict[str, str], text: str) -> float:
        """Calculate confidence score for parsed entry"""
        base_score = 0.3
        
        # Bonus for each section found
        section_bonus = len(sections) * 0.1
        
        # Bonus for text length (more content = higher confidence)
        length_bonus = min(len(text) / 1000, 0.3)
        
        # Penalty for very short entries
        if len(text) < 100:
            base_score -= 0.2
        
        confidence = base_score + section_bonus + length_bonus
        return min(max(confidence, 0.0), 1.0)

class MedicalPDFExtractor:
    """
    Advanced PDF extractor with parallel processing and validation
    """
    
    def __init__(self, pdf_path: str, output_dir: str = "extracted_medical_data"):
        self.pdf_path = Path(pdf_path)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # Initialize components
        self.text_processor = MedicalTextProcessor()
        self.entry_parser = MedicalEntryParser()
        
        # Processing settings
        self.max_workers = 4
        self.batch_size = 10
        
        # Validation
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF file not found: {self.pdf_path}")
    
    def extract_and_structure(self) -> Tuple[List[MedicalEntry], Dict[str, Any]]:
        """Main extraction and structuring pipeline"""
        logger.info(f"Starting extraction from {self.pdf_path}")
        
        # Extract raw text
        raw_text = self._extract_text_from_pdf()
        if not raw_text:
            raise RuntimeError("Failed to extract text from PDF")
        
        # Process and clean text
        cleaned_text = self.text_processor.process_text(raw_text)
        
        # Split into entries
        entry_texts = self._split_into_entries(cleaned_text)
        
        # Parse entries in parallel
        entries = self._parse_entries_parallel(entry_texts)
        
        # Filter and validate entries
        valid_entries = self._filter_entries(entries)
        
        # Generate extraction report
        report = self._generate_extraction_report(raw_text, cleaned_text, valid_entries)
        
        return valid_entries, report
    
    def _extract_text_from_pdf(self) -> str:
        """Extract text from PDF with progress tracking"""
        try:
            doc = fitz.open(self.pdf_path)
            total_pages = len(doc)
            full_text = ""
            
            logger.info(f"Processing {total_pages} pages...")
            
            for page_num in range(total_pages):
                try:
                    page = doc.load_page(page_num)
                    text = page.get_text()
                    full_text += f"\n--- PAGE {page_num + 1} ---\n{text}\n"
                    
                    if page_num % 50 == 0:
                        logger.info(f"Processed {page_num}/{total_pages} pages")
                        
                except Exception as e:
                    logger.warning(f"Failed to process page {page_num}: {e}")
                    continue
            
            doc.close()
            logger.info("PDF text extraction completed")
            return full_text
            
        except Exception as e:
            logger.error(f"PDF extraction failed: {e}")
            raise
    
    def _split_into_entries(self, text: str) -> List[Tuple[str, int]]:
        """Split text into individual medical entries with page tracking"""
        entries = []
        current_entry = ""
        current_page = 0
        
        lines = text.split('\n')
        
        for line in lines:
            # Check for page markers
            if line.startswith('--- PAGE'):
                page_match = re.search(r'PAGE (\d+)', line)
                if page_match:
                    current_page = int(page_match.group(1)) - 1
            
            # Check if this line starts a new entry
            if self._is_new_entry_start(line):
                if current_entry.strip():
                    entries.append((current_entry.strip(), current_page))
                current_entry = line
            else:
                current_entry += " " + line if current_entry else line
        
        # Add the last entry
        if current_entry.strip():
            entries.append((current_entry.strip(), current_page))
        
        return entries
    
    def _is_new_entry_start(self, line: str) -> bool:
        """Check if line indicates start of new medical entry"""
        # Look for medical entry patterns
        entry_patterns = [
            r'^[A-Z][A-Z\s]+(?:DISEASE|SYNDROME|CONDITION|INFECTION|CANCER|TUMOR)',
            r'^Definition[:\s]+[A-Z]',
            r'^[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s+(?:is|are|refers to|defined as)'
        ]
        
        return any(re.search(pattern, line, re.IGNORECASE) for pattern in entry_patterns)
    
    def _parse_entries_parallel(self, entry_texts: List[Tuple[str, int]]) -> List[MedicalEntry]:
        """Parse entries using parallel processing"""
        entries = []
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # Submit parsing tasks
            future_to_entry = {
                executor.submit(self.entry_parser.parse_entry, text, page): (text, page)
                for text, page in entry_texts
            }
            
            # Collect results
            for future in as_completed(future_to_entry):
                try:
                    entry = future.result()
                    if entry:
                        entries.append(entry)
                except Exception as e:
                    text, page = future_to_entry[future]
                    logger.warning(f"Failed to parse entry on page {page}: {e}")
        
        return entries
    
    def _filter_entries(self, entries: List[MedicalEntry]) -> List[MedicalEntry]:
        """Filter entries based on quality criteria"""
        filtered_entries = []
        
        for entry in entries:
            # Filter by confidence score
            if entry.confidence_score < 0.4:
                continue
            
            # Filter by minimum content length
            total_content = len(entry.definition + entry.description + entry.causes_and_symptoms)
            if total_content < 50:
                continue
            
            # Filter by topic quality
            if len(entry.topic) < 5 or len(entry.topic) > 200:
                continue
            
            filtered_entries.append(entry)
        
        logger.info(f"Filtered {len(entries)} entries to {len(filtered_entries)} valid entries")
        return filtered_entries
    
    def _generate_extraction_report(self, raw_text: str, cleaned_text: str, entries: List[MedicalEntry]) -> Dict[str, Any]:
        """Generate comprehensive extraction report"""
        return {
            'extraction_timestamp': time.time(),
            'pdf_path': str(self.pdf_path),
            'total_pages': len(raw_text.split('--- PAGE')),
            'raw_text_length': len(raw_text),
            'cleaned_text_length': len(cleaned_text),
            'total_entries_found': len(entries),
            'entries_by_confidence': {
                'high': len([e for e in entries if e.confidence_score >= 0.7]),
                'medium': len([e for e in entries if 0.4 <= e.confidence_score < 0.7]),
                'low': len([e for e in entries if e.confidence_score < 0.4])
            },
            'sections_coverage': self._analyze_sections_coverage(entries),
            'processing_stats': {
                'max_workers': self.max_workers,
                'batch_size': self.batch_size
            }
        }
    
    def _analyze_sections_coverage(self, entries: List[MedicalEntry]) -> Dict[str, int]:
        """Analyze coverage of different medical sections"""
        coverage = {}
        for entry in entries:
            for section_name in ['definition', 'description', 'causes_and_symptoms', 'diagnosis', 'treatment', 'prognosis', 'prevention']:
                section_value = getattr(entry, section_name)
                if section_value.strip():
                    coverage[section_name] = coverage.get(section_name, 0) + 1
        
        return coverage
    
    def save_results(self, entries: List[MedicalEntry], report: Dict[str, Any]) -> Dict[str, str]:
        """Save extraction results and report"""
        saved_files = {}
        
        try:
            # Save structured entries
            entries_data = [asdict(entry) for entry in entries]
            entries_path = self.output_dir / "structured_medical_entries.json"
            with open(entries_path, 'w', encoding='utf-8') as f:
                json.dump(entries_data, f, indent=2, ensure_ascii=False)
            saved_files['entries'] = str(entries_path)
            
            # Save extraction report
            report_path = self.output_dir / "extraction_report.json"
            with open(report_path, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
            saved_files['report'] = str(report_path)
            
            # Save training dataset
            training_data = self._create_training_dataset(entries)
            training_path = self.output_dir / "medical_training_dataset.json"
            with open(training_path, 'w', encoding='utf-8') as f:
                json.dump(training_data, f, indent=2, ensure_ascii=False)
            saved_files['training_dataset'] = str(training_path)
            
            logger.info(f"Saved {len(saved_files)} files to {self.output_dir}")
            return saved_files
            
        except Exception as e:
            logger.error(f"Failed to save results: {e}")
            raise
    
    def _create_training_dataset(self, entries: List[MedicalEntry]) -> Dict[str, Any]:
        """Create training dataset in Q&A format for RAG"""
        training_data = {
            'questions': [],
            'contexts': [],
            'answers': [],
            'metadata': []
        }
        
        for entry in entries:
            # Generate questions for each section
            if entry.definition:
                training_data['questions'].append(f"What is the definition of {entry.topic}?")
                training_data['contexts'].append(entry.definition)
                training_data['answers'].append(entry.definition)
                training_data['metadata'].append({
                    'entry_id': entry.entry_id,
                    'section': 'definition',
                    'confidence': entry.confidence_score
                })
            
            if entry.causes_and_symptoms:
                training_data['questions'].append(f"What are the causes and symptoms of {entry.topic}?")
                training_data['contexts'].append(entry.causes_and_symptoms)
                training_data['answers'].append(entry.causes_and_symptoms)
                training_data['metadata'].append({
                    'entry_id': entry.entry_id,
                    'section': 'causes_and_symptoms',
                    'confidence': entry.confidence_score
                })
            
            if entry.diagnosis:
                training_data['questions'].append(f"How is {entry.topic} diagnosed?")
                training_data['contexts'].append(entry.diagnosis)
                training_data['answers'].append(entry.diagnosis)
                training_data['metadata'].append({
                    'entry_id': entry.entry_id,
                    'section': 'diagnosis',
                    'confidence': entry.confidence_score
                })
            
            if entry.treatment:
                training_data['questions'].append(f"What are the treatment options for {entry.topic}?")
                training_data['contexts'].append(entry.treatment)
                training_data['answers'].append(entry.treatment)
                training_data['metadata'].append({
                    'entry_id': entry.entry_id,
                    'section': 'treatment',
                    'confidence': entry.confidence_score
                })
        
        return training_data

def main():
    """Main function with enhanced error handling and progress tracking"""
    print("🏥 Enhanced Medical PDF Data Extractor")
    print("=" * 60)
    
    try:
        # Initialize extractor
        pdf_path = "data/71763-gale-encyclopedia-of-medicine.-vol.-1.-2nd-ed.pdf"
        extractor = MedicalPDFExtractor(pdf_path)
        
        print(" Step 1: Extracting and structuring medical data...")
        entries, report = extractor.extract_and_structure()
        
        print("💾 Step 2: Saving results...")
        saved_files = extractor.save_results(entries, report)
        
        print("\n✅ Extraction completed successfully!")
        print(f"📊 Created {len(entries)} medical entries")
        print(f"📁 Files saved in: {extractor.output_dir}")
        
        # Display summary
        print(f"\n Extraction Summary:")
        print(f"  - Total entries: {report['total_entries_found']}")
        print(f"  - High confidence: {report['entries_by_confidence']['high']}")
        print(f"  - Medium confidence: {report['entries_by_confidence']['medium']}")
        print(f"  - Processing time: {time.time() - report['extraction_timestamp']:.2f}s")
        
        print(f"\n📁 Generated Files:")
        for file_type, file_path in saved_files.items():
            print(f"  - {file_type}: {file_path}")
        
    except FileNotFoundError as e:
        print(f"❌ File not found: {e}")
        print("Please ensure the PDF file is in the data/ directory")
    except Exception as e:
        print(f"❌ Extraction failed: {e}")
        logger.error(f"Main execution error: {e}")

if __name__ == "__main__":
    main()
