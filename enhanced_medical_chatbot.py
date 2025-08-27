import os
import json
from pathlib import Path
import pypdf
from typing import Dict, List, Any
import re
import chainlit as cl
from medical_dataset import MEDICAL_DATASET, get_disease_by_name, search_diseases_by_symptom, get_all_disease_names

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

class EnhancedMedicalChatbot:
    def __init__(self):
        self.medical_knowledge = {}
        self.expanded_knowledge = {}
        self.healthcare_dataset = None
        self.medical_dataset = MEDICAL_DATASET  # Add the new dataset
        self.load_medical_knowledge()
    
    def load_medical_knowledge(self):
        """Load processed medical knowledge"""
        try:
            knowledge_file = Path("processed_medical_knowledge.json")
            if knowledge_file.exists():
                with open(knowledge_file, 'r', encoding='utf-8') as f:
                    self.medical_knowledge = json.load(f)
                print(f"✓ Loaded medical knowledge from {len(self.medical_knowledge)} documents")
            else:
                print("⚠ No processed medical knowledge found. Run medical_data_processor.py first.")
        except Exception as e:
            print(f"✗ Error loading medical knowledge: {e}")
        
        # Load the medical dataset
        print(f"✓ Loaded medical dataset with {len(self.medical_dataset)} diseases")
    
    def load_expanded_medical_knowledge(self):
        """Load expanded medical knowledge from training data"""
        try:
            # Import the expanded knowledge directly
            from expanded_medical_knowledge import EXPANDED_MEDICAL_KNOWLEDGE
            self.expanded_knowledge = EXPANDED_MEDICAL_KNOWLEDGE
            print(f"✓ Loaded {len(self.expanded_knowledge)} expanded medical conditions")
        except Exception as e:
            print(f"✗ Error loading expanded knowledge: {e}")
            # Fallback: try to load from JSON file
            try:
                expanded_file = Path("expanded_medical_knowledge.json")
                if expanded_file.exists():
                    with open(expanded_file, 'r', encoding='utf-8') as f:
                        self.expanded_knowledge = json.load(f)
                    print(f"✓ Loaded {len(self.expanded_knowledge)} conditions from JSON")
            except Exception as e2:
                print(f"✗ Error loading expanded knowledge JSON: {e2}")
    
    def load_healthcare_dataset(self):
        """Load healthcare dataset from Kaggle"""
        try:
            from healthcare_dataset_loader import HealthcareDatasetLoader
            loader = HealthcareDatasetLoader()
            self.healthcare_dataset = loader.load_dataset()
            if self.healthcare_dataset is not None:
                print(f"✓ Loaded healthcare dataset with {self.healthcare_dataset.shape[0]} records")
            else:
                print("⚠ Healthcare dataset not available")
        except Exception as e:
            print(f"✗ Error loading healthcare dataset: {e}")
    
    def search_medical_knowledge(self, query: str) -> List[Dict[str, Any]]:
        """Search medical knowledge for relevant information"""
        if not self.medical_knowledge:
            return []
        
        query_lower = query.lower()
        results = []
        
        for doc_name, doc_data in self.medical_knowledge.items():
            relevance_score = 0
            
            # Check if query terms appear in the document
            if query_lower in doc_data['raw_text'].lower():
                relevance_score += 10
            
            # Check medical terms
            for term in doc_data.get('medical_terms', []):
                if query_lower in term.lower():
                    relevance_score += 5
            
            # Check sections
            for section_name, section_content in doc_data.get('sections', {}).items():
                if query_lower in section_content.lower():
                    relevance_score += 3
            
            if relevance_score > 0:
                results.append({
                    'document': doc_name,
                    'source': doc_data.get('source', 'Unknown'),
                    'relevance_score': relevance_score,
                    'sections': list(doc_data.get('sections', {}).keys()),
                    'medical_terms_count': doc_data.get('statistics', {}).get('unique_medical_terms', 0)
                })
        
        # Sort by relevance score
        results.sort(key=lambda x: x['relevance_score'], reverse=True)
        return results[:5]  # Return top 5 results
    
    def extract_detailed_medical_info(self, query: str, max_chars: int = 3000) -> str:
        """Extract detailed medical information for a specific query"""
        if not self.medical_knowledge:
            return "No medical knowledge available."
        
        query_lower = query.lower()
        detailed_info = []
        
        for doc_name, doc_data in self.medical_knowledge.items():
            # Search in raw text for detailed information
            text_lower = doc_data['raw_text'].lower()
            
            # Find relevant sections containing the query
            if query_lower in text_lower:
                # Find the context around the query
                start_idx = text_lower.find(query_lower)
                if start_idx != -1:
                    # Extract a larger context (before and after the query)
                    context_start = max(0, start_idx - 1000)
                    context_end = min(len(doc_data['raw_text']), start_idx + 2000)
                    
                    context_text = doc_data['raw_text'][context_start:context_end]
                    
                    # Clean up the context
                    context_text = re.sub(r'\s+', ' ', context_text)
                    context_text = context_text.strip()
                    
                    if len(context_text) > 100:  # Only include meaningful content
                        detailed_info.append(f"📖 **{doc_name}**\n{context_text}\n")
        
        if detailed_info:
            # Combine all found information
            combined_info = "\n".join(detailed_info)
            
            # Truncate if too long
            if len(combined_info) > max_chars:
                combined_info = combined_info[:max_chars] + "...\n\n[Content truncated for readability. Ask for specific aspects for more details.]"
            
            return combined_info
        else:
            return f"No detailed medical information found for '{query}' in the available documents."
    
    def get_medical_summary(self) -> str:
        """Get summary of available medical knowledge"""
        if not self.medical_knowledge:
            return "No medical knowledge available. Please run the data processor first."
        
        summary = "📚 AVAILABLE MEDICAL KNOWLEDGE\n"
        summary += "=" * 40 + "\n\n"
        
        for doc_name, doc_data in self.medical_knowledge.items():
            summary += f"📖 {doc_name}\n"
            summary += f"   📄 Source: {doc_data['source']}\n"
            summary += f"    Content: {doc_data['statistics']['total_words']:,} words\n"
            summary += f"   🏥 Medical Terms: {doc_data['statistics']['unique_medical_terms']}\n"
            summary += f"   📋 Sections: {', '.join(doc_data['sections'].keys())}\n\n"
        
        return summary

    def search_medical_dataset(self, query: str) -> dict:
        """Search the medical dataset for diseases and symptoms"""
        query_lower = query.lower()
        results = {
            'diseases_found': [],
            'symptoms_matched': [],
            'total_results': 0
        }
        
        # Search by disease name
        for disease in self.medical_dataset:
            if query_lower in disease["disease_name"].lower():
                results['diseases_found'].append(disease)
            
            # Search by symptoms - Handle both dict and list formats
            symptoms_data = disease.get("symptoms", {})
            if isinstance(symptoms_data, dict):
                # Handle structured symptoms by source (e.g., Asthma, Diabetes)
                for source, symptoms in symptoms_data.items():
                    if isinstance(symptoms, list):
                        for symptom in symptoms:
                            if query_lower in symptom.lower():
                                results['symptoms_matched'].append({
                                    'disease': disease["disease_name"],
                                    'symptom': symptom,
                                    'source': source
                                })
            elif isinstance(symptoms_data, list):
                # Handle simple symptom lists (e.g., Malaria, TB, etc.)
                for symptom in symptoms_data:
                    if query_lower in symptom.lower():
                        results['symptoms_matched'].append({
                            'disease': disease["disease_name"],
                            'symptom': symptom,
                            'source': "General"
                        })
        
        results['total_results'] = len(results['diseases_found']) + len(results['symptoms_matched'])
        return results
    
    def get_disease_information(self, disease_name: str) -> str:
        """Get comprehensive information about a specific disease"""
        disease = get_disease_by_name(disease_name)
        if not disease:
            return f"No information found for '{disease_name}' in the medical dataset."
        
        response = f"🏥 **{disease['disease_name']}**\n\n"
        response += f"**Definition:** {disease['definition']}\n\n"
        
        # Symptoms from all sources - Handle both dict and list formats
        response += "**Symptoms:**\n"
        symptoms_data = disease.get('symptoms', {})
        if isinstance(symptoms_data, dict):
            # Handle structured symptoms by source (e.g., Asthma, Diabetes)
            for source, symptoms in symptoms_data.items():
                if isinstance(symptoms, list):
                    response += f"• **{source}:** {', '.join(symptoms)}\n"
        elif isinstance(symptoms_data, list):
            # Handle simple symptom lists (e.g., Malaria, TB, etc.)
            response += f"• **General:** {', '.join(symptoms_data)}\n"
        response += "\n"
        
        # Risk factors and causes - Handle both dict and list formats
        if 'risk_factors_causes' in disease:
            response += "**Risk Factors & Causes:**\n"
            factors_data = disease['risk_factors_causes']
            if isinstance(factors_data, dict):
                for source, factors in factors_data.items():
                    if isinstance(factors, list):
                        response += f"• **{source}:** {', '.join(factors)}\n"
            elif isinstance(factors_data, list):
                response += f"• **General:** {', '.join(factors_data)}\n"
            response += "\n"
        elif 'causes_risk_factors' in disease:
            response += "**Risk Factors & Causes:**\n"
            factors_data = disease['causes_risk_factors']
            if isinstance(factors_data, dict):
                for source, factors in factors_data.items():
                    if isinstance(factors, list):
                        response += f"• **{source}:** {', '.join(factors)}\n"
            elif isinstance(factors_data, list):
                response += f"• **General:** {', '.join(factors_data)}\n"
            response += "\n"
        
        # Prevention and management - Handle both dict and list formats
        response += "**Prevention & Management:**\n"
        prevention_data = disease.get('prevention_management', {})
        if isinstance(prevention_data, dict):
            for source, strategies in prevention_data.items():
                if isinstance(strategies, list):
                    response += f"• **{source}:** {', '.join(strategies)}\n"
                else:
                    response += f"• **{source}:** {strategies}\n"
        elif isinstance(prevention_data, list):
            response += f"• **General:** {', '.join(prevention_data)}\n"
        response += "\n"
        
        # Additional information
        if 'types' in disease:
            response += f"**Types:** {', '.join(disease['types'])}\n\n"
        
        if 'emergency_symptoms' in disease:
            response += "**⚠️ Emergency Symptoms (Seek Immediate Care):**\n"
            for symptom in disease['emergency_symptoms']:
                response += f"• {symptom}\n"
            response += "\n"
        
        # Sources
        response += f"**Sources:** {', '.join(disease['source_references'])}\n\n"
        response += "⚠️ **Medical Disclaimer**: This information is for educational purposes only and should not replace professional medical advice."
        
        return response
    
    def get_symptom_analysis(self, symptom: str) -> str:
        """Analyze a symptom and find related diseases"""
        matching_diseases = search_diseases_by_symptom(symptom)
        
        if not matching_diseases:
            return f"No diseases found associated with the symptom: '{symptom}'"
        
        response = f"🔍 **Symptom Analysis: {symptom.title()}**\n\n"
        response += "**Associated Diseases:**\n\n"
        
        # Group by disease
        disease_groups = {}
        for match in matching_diseases:
            disease_name = match['disease']
            if disease_name not in disease_groups:
                disease_groups[disease_name] = []
            disease_groups[disease_name].append(match)
        
        for disease_name, matches in disease_groups.items():
            response += f"🏥 **{disease_name}**\n"
            for match in matches:
                response += f"• **{match['source']}:** {match['matched_symptoms'][0]}\n"
            response += "\n"
        
        response += "💡 **Recommendation**: If you experience these symptoms, consult with a healthcare provider for proper diagnosis and treatment."
        
        return response
    
    def get_dataset_summary(self) -> str:
        """Get summary of the medical dataset"""
        summary = "📊 **MEDICAL DATASET SUMMARY**\n"
        summary += "=" * 40 + "\n\n"
        
        summary += f"**Total Diseases:** {len(self.medical_dataset)}\n"
        summary += f"**Sources:** {', '.join(set([source for disease in self.medical_dataset for source in disease['source_references']]))}\n\n"
        
        summary += "**Available Diseases:**\n"
        for disease in self.medical_dataset:
            summary += f"• **{disease['disease_name']}** - {disease['category'].title() if 'category' in disease else 'General'}\n"
            summary += f"  Sources: {', '.join(disease['source_references'])}\n\n"
        
        return summary

# Initialize the enhanced chatbot
medical_chatbot = EnhancedMedicalChatbot()

@cl.on_chat_start
async def start():
    """Initialize the enhanced medical chatbot"""
    try:
        if medical_chatbot.medical_knowledge:
            welcome_msg = f"""🏥 Welcome to the Enhanced Medical Chatbot!

I have access to comprehensive medical knowledge from {len(medical_chatbot.medical_knowledge)} medical documents.

{medical_chatbot.get_medical_summary()}

You can ask me about:
• Medical conditions and symptoms
• Treatment options and procedures
• Medical terminology and concepts
• Information from specific medical documents
• General health questions

**I will provide complete, detailed medical answers from your documents!**

How can I assist you today?"""
        else:
            welcome_msg = """🏥 Welcome to the Medical Chatbot!

⚠ Note: Medical knowledge base not loaded.
Please run 'python enhanced_medical_chatbot.py' first to load medical documents.

I'm still here to help with general questions!"""
        
        await cl.Message(content=welcome_msg).send()
        
    except Exception as e:
        await cl.Message(content=f"Error during startup: {str(e)}").send()

@cl.on_message
async def main(message: cl.Message):
    """Handle user messages with enhanced medical knowledge and dataset"""
    try:
        user_input = message.content.lower()
        
        if "summary" in user_input or "overview" in user_input:
            # Provide medical knowledge summary
            response = medical_chatbot.get_medical_summary()
            
        elif "dataset" in user_input or "database" in user_input:
            # Show dataset summary
            response = medical_chatbot.get_dataset_summary()
            
        elif "search" in user_input or "find" in user_input:
            # Extract search query
            query = message.content.replace("search", "").replace("find", "").strip()
            if query:
                # First search the medical dataset
                dataset_results = medical_chatbot.search_medical_dataset(query)
                
                if dataset_results['total_results'] > 0:
                    # Found in dataset
                    if dataset_results['diseases_found']:
                        disease = dataset_results['diseases_found'][0]
                        response = medical_chatbot.get_disease_information(disease['disease_name'])
                    else:
                        response = medical_chatbot.get_symptom_analysis(query)
                else:
                    # Fallback to document search
                    detailed_info = medical_chatbot.extract_detailed_medical_info(query)
                    response = f"🔍 **Search Results for '{query}':**\n\n{detailed_info}"
            else:
                response = "Please provide a search term. For example: 'search diabetes' or 'find asthma symptoms'"
                
        elif "symptom" in user_input:
            # Extract symptom query
            symptom_query = message.content.replace("symptom", "").replace("symptoms", "").strip()
            if symptom_query:
                response = medical_chatbot.get_symptom_analysis(symptom_query)
            else:
                response = "Please specify a symptom. For example: 'symptom chest pain' or 'symptoms of diabetes'"
                
        elif "disease" in user_input:
            # Extract disease query
            disease_query = message.content.replace("disease", "").replace("diseases", "").strip()
            if disease_query:
                response = medical_chatbot.get_disease_information(disease_query)
            else:
                response = "Please specify a disease. For example: 'disease asthma' or 'tell me about diabetes'"
                
        elif "help" in user_input:
            response = """🆘 HELP - Available Commands:

• **Ask about diseases**: "Tell me about asthma" or "disease diabetes"
• **Ask about symptoms**: "symptom chest pain" or "symptoms of diabetes"
• **Search medical information**: "search diabetes" or "find asthma"
• **Get document overview**: "summary" or "overview"
• **View dataset**: "dataset" or "database"
• **General questions**: Ask any medical or health-related question

**I have access to:**
• Medical documents (PDFs)
• Comprehensive disease database (WHO, CDC, MedlinePlus, NHS)
• Symptom analysis and disease matching

**I will provide comprehensive medical answers from multiple sources!**"""
            
        else:
            # General medical knowledge search
            if medical_chatbot.medical_knowledge or medical_chatbot.medical_dataset:
                # First try the medical dataset
                dataset_results = medical_chatbot.search_medical_dataset(message.content)
                
                if dataset_results['total_results'] > 0:
                    # Found in dataset
                    if dataset_results['diseases_found']:
                        disease = dataset_results['diseases_found'][0]
                        response = medical_chatbot.get_disease_information(disease['disease_name'])
                    else:
                        response = medical_chatbot.get_symptom_analysis(message.content)
                else:
                    # Fallback to document search
                    if medical_chatbot.medical_knowledge:
                        detailed_info = medical_chatbot.extract_detailed_medical_info(message.content)
                        
                        if "No detailed medical information found" not in detailed_info:
                            response = f"🏥 **Medical Information for '{message.content}':**\n\n{detailed_info}"
                        else:
                            response = f"I couldn't find specific medical information for '{message.content}' in the available sources. Try asking about specific diseases like 'asthma' or 'diabetes', or use 'help' for guidance."
                    else:
                        response = f"I received your message: '{message.content}'. I have access to the medical dataset with information about asthma and diabetes. Try asking about these specific conditions!"
            else:
                response = f"I received your message: '{message.content}'. I'm here to help, though I don't currently have access to the medical knowledge base."
        
        await cl.Message(content=response).send()
        
    except Exception as e:
        await cl.Message(content=f"Error processing your request: {str(e)}").send()

# Main execution for data processing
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