import os
import json
from pathlib import Path
import pypdf
from typing import Dict, List, Any
import re

class MedicalDataProcessor:
    def __init__(self, data_folder: str = "data"):
        self.data_folder = Path(data_folder)
        self.medical_knowledge = {}
        self.processed_data = {}
        
    def extract_text_from_pdf(self, pdf_path: Path) -> str:
        """Extract text content from a PDF file"""
        try:
            text = ""
            with open(pdf_path, 'rb') as file:
                pdf_reader = pypdf.PdfReader(file)
                
                print(f"Processing {pdf_path.name} - {len(pdf_reader.pages)} pages")
                
                for page_num, page in enumerate(pdf_reader.pages):
                    try:
                        page_text = page.extract_text()
                        if page_text.strip():
                            text += f"\n--- Page {page_num + 1} ---\n{page_text}\n"
                        
                        # Progress indicator
                        if (page_num + 1) % 50 == 0:
                            print(f"  Processed {page_num + 1} pages...")
                            
                    except Exception as e:
                        print(f"  Error on page {page_num + 1}: {e}")
                        continue
                        
            return text
            
        except Exception as e:
            print(f"Error processing {pdf_path}: {e}")
            return ""
    
    def process_medical_text(self, text: str, source: str) -> Dict[str, Any]:
        """Process and structure medical text content"""
        # Clean and structure the text
        cleaned_text = self.clean_text(text)
        
        # Extract medical terms and concepts
        medical_terms = self.extract_medical_terms(cleaned_text)
        
        # Create structured data
        processed_data = {
            "source": source,
            "raw_text": cleaned_text,
            "medical_terms": medical_terms,
            "sections": self.extract_sections(cleaned_text),
            "statistics": {
                "total_characters": len(cleaned_text),
                "total_words": len(cleaned_text.split()),
                "unique_medical_terms": len(set(medical_terms))
            }
        }
        
        return processed_data
    
    def clean_text(self, text: str) -> str:
        """Clean and normalize text content"""
        # Remove excessive whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove page markers
        text = re.sub(r'--- Page \d+ ---', '', text)
        
        # Clean up common PDF artifacts
        text = re.sub(r'[^\w\s\-\.\,\;\:\!\?\(\)\[\]\{\}]', ' ', text)
        
        return text.strip()
    
    def extract_medical_terms(self, text: str) -> List[str]:
        """Extract potential medical terms from text"""
        # Common medical term patterns
        medical_patterns = [
            r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s+(?:syndrome|disease|disorder|condition|infection|tumor|cancer|tumor)\b',
            r'\b(?:diagnosis|treatment|symptoms|prognosis|etiology|pathology|anatomy|physiology)\b',
            r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s+(?:test|scan|examination|procedure|surgery|therapy|medication|drug)\b',
            r'\b(?:heart|lung|brain|liver|kidney|stomach|intestine|muscle|bone|blood|nerve)\b',
            r'\b(?:diabetes|hypertension|arthritis|asthma|epilepsy|depression|anxiety|obesity|anemia)\b'
        ]
        
        medical_terms = []
        for pattern in medical_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            medical_terms.extend(matches)
        
        return list(set(medical_terms))
    
    def extract_sections(self, text: str) -> Dict[str, str]:
        """Extract potential sections from medical text"""
        # Look for common medical document sections
        section_patterns = {
            "introduction": r"(?:introduction|overview|background)",
            "symptoms": r"(?:symptoms|signs|clinical presentation)",
            "diagnosis": r"(?:diagnosis|diagnostic|testing)",
            "treatment": r"(?:treatment|therapy|management|intervention)",
            "prognosis": r"(?:prognosis|outcome|progression)",
            "prevention": r"(?:prevention|preventive|risk factors)",
            "complications": r"(?:complications|side effects|adverse effects)"
        }
        
        sections = {}
        for section_name, pattern in section_patterns.items():
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                # Extract text around these terms
                start_idx = text.lower().find(matches[0].lower())
                if start_idx != -1:
                    end_idx = min(start_idx + 1000, len(text))
                    sections[section_name] = text[start_idx:end_idx].strip()
        
        return sections
    
    def process_all_medical_documents(self) -> Dict[str, Any]:
        """Process all medical documents in the data folder"""
        print("Starting medical document processing...")
        
        # Get all PDF files
        pdf_files = list(self.data_folder.glob("*.pdf"))
        print(f"Found {len(pdf_files)} PDF files to process")
        
        for pdf_file in pdf_files:
            print(f"\n{'='*60}")
            print(f"Processing: {pdf_file.name}")
            print(f"{'='*60}")
            
            # Extract text
            text_content = self.extract_text_from_pdf(pdf_file)
            
            if text_content:
                # Process the extracted text
                processed_data = self.process_medical_text(text_content, pdf_file.name)
                
                # Store the processed data
                self.processed_data[pdf_file.stem] = processed_data
                
                print(f"✓ Successfully processed {pdf_file.name}")
                print(f"  - Characters: {processed_data['statistics']['total_characters']:,}")
                print(f"  - Words: {processed_data['statistics']['total_words']:,}")
                print(f"  - Medical terms: {processed_data['statistics']['unique_medical_terms']}")
            else:
                print(f"✗ Failed to extract text from {pdf_file.name}")
        
        return self.processed_data
    
    def save_processed_data(self, output_file: str = "processed_medical_knowledge.json"):
        """Save processed medical data to JSON file"""
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(self.processed_data, f, indent=2, ensure_ascii=False)
            
            print(f"\n✓ Processed medical data saved to {output_file}")
            return True
            
        except Exception as e:
            print(f"✗ Error saving data: {e}")
            return False
    
    def generate_summary_report(self) -> str:
        """Generate a summary report of processed medical data"""
        if not self.processed_data:
            return "No medical data has been processed yet."
        
        report = "MEDICAL DATA PROCESSING SUMMARY REPORT\n"
        report += "=" * 50 + "\n\n"
        
        total_chars = 0
        total_words = 0
        total_terms = 0
        
        for doc_name, data in self.processed_data.items():
            report += f"📄 {doc_name}\n"
            report += f"   Source: {data['source']}\n"
            report += f"   Characters: {data['statistics']['total_characters']:,}\n"
            report += f"   Words: {data['statistics']['total_words']:,}\n"
            report += f"   Medical Terms: {data['statistics']['unique_medical_terms']}\n"
            report += f"   Sections Found: {', '.join(data['sections'].keys())}\n"
            report += "\n"
            
            total_chars += data['statistics']['total_characters']
            total_words += data['statistics']['total_words']
            total_terms += data['statistics']['unique_medical_terms']
        
        report += f"📊 TOTAL SUMMARY\n"
        report += f"   Total Documents: {len(self.processed_data)}\n"
        report += f"   Total Characters: {total_chars:,}\n"
        report += f"   Total Words: {total_words:,}\n"
        report += f"   Total Medical Terms: {total_terms}\n"
        
        return report

# Main execution
if __name__ == "__main__":
    print("🏥 MEDICAL DATA PROCESSOR")
    print("=" * 40)
    
    # Initialize processor
    processor = MedicalDataProcessor()
    
    # Process all medical documents
    processed_data = processor.process_all_medical_documents()
    
    # Save processed data
    processor.save_processed_data()
    
    # Generate and display summary report
    summary = processor.generate_summary_report()
    print("\n" + summary)
    
    print("\n🎉 Medical data processing completed!")
    print("You can now use this data in your medical chatbot!")
