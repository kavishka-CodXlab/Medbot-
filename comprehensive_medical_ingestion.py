from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
import json
import os

DATA_PATH = 'data/'
DB_FAISS_PATH = 'vectorstore/db_faiss'
EXPANDED_KNOWLEDGE_PATH = 'expanded_medical_knowledge.json'
COMPREHENSIVE_KNOWLEDGE_PATH = 'comprehensive_medical_knowledge.json'

def load_comprehensive_medical_knowledge():
    """Load the comprehensive medical knowledge with multiple datasets"""
    try:
        with open(COMPREHENSIVE_KNOWLEDGE_PATH, 'r') as f:
            knowledge = json.load(f)
        
        documents = []
        
        # Process diseases
        for disease, info in knowledge.get('diseases', {}).items():
            disease_text = f"Disease: {disease}\n"
            disease_text += f"Description: {info.get('description', '')}\n"
            
            for key, value in info.items():
                if key != 'description' and isinstance(value, list):
                    disease_text += f"{key.replace('_', ' ').title()}: {', '.join(value)}\n"
                elif key != 'description':
                    disease_text += f"{key.replace('_', ' ').title()}: {value}\n"
            
            doc = Document(
                page_content=disease_text,
                metadata={
                    "source": "comprehensive_medical_knowledge",
                    "category": "disease",
                    "disease": disease,
                    "type": "disease_information"
                }
            )
            documents.append(doc)
        
        # Process pediatric care
        for care_type, info in knowledge.get('pediatric_care', {}).items():
            care_text = f"Pediatric Care: {care_type.replace('_', ' ').title()}\n"
            care_text += f"Description: {info.get('description', '')}\n"
            
            for key, value in info.items():
                if key != 'description' and isinstance(value, list):
                    care_text += f"{key.replace('_', ' ').title()}: {', '.join(value)}\n"
                elif key != 'description' and isinstance(value, dict):
                    care_text += f"{key.replace('_', ' ').title()}:\n"
                    for sub_key, sub_value in value.items():
                        if isinstance(sub_value, list):
                            care_text += f"  {sub_key.replace('_', ' ').title()}: {', '.join(sub_value)}\n"
                        else:
                            care_text += f"  {sub_key.replace('_', ' ').title()}: {sub_value}\n"
                elif key != 'description':
                    care_text += f"{key.replace('_', ' ').title()}: {value}\n"
            
            doc = Document(
                page_content=care_text,
                metadata={
                    "source": "comprehensive_medical_knowledge",
                    "category": "pediatric_care",
                    "care_type": care_type,
                    "type": "pediatric_care_guidelines"
                }
            )
            documents.append(doc)
        
        # Process geriatric care
        for care_type, info in knowledge.get('geriatric_care', {}).items():
            care_text = f"Geriatric Care: {care_type.replace('_', ' ').title()}\n"
            care_text += f"Description: {info.get('description', '')}\n"
            
            for key, value in info.items():
                if key != 'description' and isinstance(value, list):
                    care_text += f"{key.replace('_', ' ').title()}: {', '.join(value)}\n"
                elif key != 'description' and isinstance(value, dict):
                    care_text += f"{key.replace('_', ' ').title()}:\n"
                    for sub_key, sub_value in value.items():
                        if isinstance(sub_value, list):
                            care_text += f"  {sub_key.replace('_', ' ').title()}: {', '.join(sub_value)}\n"
                        else:
                            care_text += f"  {sub_key.replace('_', ' ').title()}: {sub_value}\n"
                elif key != 'description':
                    care_text += f"{key.replace('_', ' ').title()}: {value}\n"
            
            doc = Document(
                page_content=care_text,
                metadata={
                    "source": "comprehensive_medical_knowledge",
                    "category": "geriatric_care",
                    "care_type": care_type,
                    "type": "geriatric_care_guidelines"
                }
            )
            documents.append(doc)
        
        # Process mental health
        for condition, info in knowledge.get('mental_health', {}).items():
            condition_text = f"Mental Health: {condition.replace('_', ' ').title()}\n"
            condition_text += f"Description: {info.get('description', '')}\n"
            
            for key, value in info.items():
                if key != 'description' and isinstance(value, list):
                    condition_text += f"{key.replace('_', ' ').title()}: {', '.join(value)}\n"
                elif key != 'description' and isinstance(value, dict):
                    condition_text += f"{key.replace('_', ' ').title()}:\n"
                    for sub_key, sub_value in value.items():
                        if isinstance(sub_value, list):
                            condition_text += f"  {sub_key.replace('_', ' ').title()}: {', '.join(sub_value)}\n"
                        else:
                            condition_text += f"  {sub_key.replace('_', ' ').title()}: {sub_value}\n"
                elif key != 'description':
                    condition_text += f"{key.replace('_', ' ').title()}: {value}\n"
            
            doc = Document(
                page_content=condition_text,
                metadata={
                    "source": "comprehensive_medical_knowledge",
                    "category": "mental_health",
                    "condition": condition,
                    "type": "mental_health_information"
                }
            )
            documents.append(doc)
        
        # Process symptoms
        for symptom, info in knowledge.get('symptoms', {}).items():
            symptom_text = f"Symptom: {symptom.replace('_', ' ').title()}\n"
            symptom_text += f"Description: {info.get('description', '')}\n"
            
            for key, value in info.items():
                if key != 'description' and isinstance(value, list):
                    symptom_text += f"{key.replace('_', ' ').title()}: {', '.join(value)}\n"
                elif key != 'description' and isinstance(value, dict):
                    symptom_text += f"{key.replace('_', ' ').title()}:\n"
                    for sub_key, sub_value in value.items():
                        symptom_text += f"  {sub_key.replace('_', ' ').title()}: {sub_value}\n"
                elif key != 'description':
                    symptom_text += f"{key.replace('_', ' ').title()}: {value}\n"
            
            doc = Document(
                page_content=symptom_text,
                metadata={
                    "source": "comprehensive_medical_knowledge",
                    "category": "symptom",
                    "symptom": symptom,
                    "type": "symptom_information"
                }
            )
            documents.append(doc)
        
        # Process medications
        for medication, info in knowledge.get('medications', {}).items():
            med_text = f"Medication: {medication.title()}\n"
            med_text += f"Generic Name: {info.get('generic_name', '')}\n"
            med_text += f"Drug Class: {info.get('drug_class', '')}\n"
            
            for key, value in info.items():
                if key not in ['generic_name', 'drug_class'] and isinstance(value, list):
                    med_text += f"{key.replace('_', ' ').title()}: {', '.join(value)}\n"
                elif key not in ['generic_name', 'drug_class']:
                    med_text += f"{key.replace('_', ' ').title()}: {value}\n"
            
            doc = Document(
                page_content=med_text,
                metadata={
                    "source": "comprehensive_medical_knowledge",
                    "category": "medication",
                    "medication": medication,
                    "type": "medication_information"
                }
            )
            documents.append(doc)
        
        # Process emergency protocols
        for protocol, info in knowledge.get('emergency_protocols', {}).items():
            protocol_text = f"Emergency Protocol: {protocol.replace('_', ' ').title()}\n"
            protocol_text += f"Description: {info.get('description', '')}\n"
            
            for key, value in info.items():
                if key != 'description' and isinstance(value, list):
                    protocol_text += f"{key.replace('_', ' ').title()}: {', '.join(value)}\n"
                elif key != 'description':
                    protocol_text += f"{key.replace('_', ' ').title()}: {value}\n"
            
            doc = Document(
                page_content=protocol_text,
                metadata={
                    "source": "comprehensive_medical_knowledge",
                    "category": "emergency",
                    "protocol": protocol,
                    "type": "emergency_protocol"
                }
            )
            documents.append(doc)
        
        # Process preventive care
        for care, info in knowledge.get('preventive_care', {}).items():
            care_text = f"Preventive Care: {care.replace('_', ' ').title()}\n"
            care_text += f"Description: {info.get('description', '')}\n"
            
            for key, value in info.items():
                if key != 'description' and isinstance(value, list):
                    care_text += f"{key.replace('_', ' ').title()}: {', '.join(value)}\n"
                elif key != 'description' and isinstance(value, dict):
                    care_text += f"{key.replace('_', ' ').title()}:\n"
                    for sub_key, sub_value in value.items():
                        care_text += f"  {sub_key.replace('_', ' ').title()}: {sub_value}\n"
                elif key != 'description':
                    care_text += f"{key.replace('_', ' ').title()}: {value}\n"
            
            doc = Document(
                page_content=care_text,
                metadata={
                    "source": "comprehensive_medical_knowledge",
                    "category": "preventive_care",
                    "care_type": care,
                    "type": "preventive_care_guidelines"
                }
            )
            documents.append(doc)
        
        print(f"✅ Loaded {len(documents)} comprehensive medical documents")
        return documents
    except Exception as e:
        print(f"❌ Error loading comprehensive knowledge: {e}")
        return []

def load_expanded_medical_knowledge():
    """Load the original expanded medical knowledge as backup"""
    try:
        with open(EXPANDED_KNOWLEDGE_PATH, 'r') as f:
            knowledge = json.load(f)
        
        documents = []
        for disease, info in knowledge.items():
            disease_text = f"Disease: {disease}\n"
            disease_text += f"Description: {info.get('description', '')}\n"
            
            for key, value in info.items():
                if key != 'description' and isinstance(value, list):
                    disease_text += f"{key.replace('_', ' ').title()}: {', '.join(value)}\n"
                elif key != 'description':
                    disease_text += f"{key.replace('_', ' ').title()}: {value}\n"
            
            doc = Document(
                page_content=disease_text,
                metadata={
                    "source": "expanded_medical_knowledge",
                    "category": "disease",
                    "disease": disease,
                    "type": "disease_information"
                }
            )
            documents.append(doc)
        
        print(f"✅ Loaded {len(documents)} documents from expanded knowledge")
        return documents
    except Exception as e:
        print(f"❌ Error loading expanded knowledge: {e}")
        return []

def load_pdf_documents():
    """Load PDF documents from data folder"""
    try:
        loader = DirectoryLoader(DATA_PATH, glob='*.pdf', loader_cls=PyPDFLoader)
        documents = loader.load()
        print(f"✅ Loaded {len(documents)} PDF documents")
        return documents
    except Exception as e:
        print(f"❌ Error loading PDFs: {e}")
        return []

def create_comprehensive_vector_db():
    """Create vector database with all medical knowledge sources"""
    print("🚀 Starting comprehensive medical data ingestion...")
    
    # Load all data sources
    all_documents = []
    
    # 1. Load comprehensive medical knowledge (new enhanced datasets)
    comprehensive_docs = load_comprehensive_medical_knowledge()
    all_documents.extend(comprehensive_docs)
    
    # 2. Load original expanded medical knowledge (as backup)
    expanded_docs = load_expanded_medical_knowledge()
    all_documents.extend(expanded_docs)
    
    # 3. Load PDF documents
    pdf_docs = load_pdf_documents()
    all_documents.extend(pdf_docs)
    
    if not all_documents:
        print("❌ No documents loaded. Check your data sources.")
        return
    
    print(f" Total documents to process: {len(all_documents)}")
    
    # Split documents into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    texts = text_splitter.split_documents(all_documents)
    print(f"✂️ Created {len(texts)} text chunks")
    
    # Create embeddings
    print("🔍 Creating embeddings...")
    embeddings = HuggingFaceEmbeddings(
        model_name='sentence-transformers/all-MiniLM-L6-v2',
        model_kwargs={'device': 'cpu'}
    )
    
    # Create and save vector database
    print("💾 Creating FAISS vector database...")
    db = FAISS.from_documents(texts, embeddings)
    db.save_local(DB_FAISS_PATH)
    
    print(f"✅ Comprehensive vector database created successfully!")
    print(f"📊 Database contains:")
    print(f"   - {len(comprehensive_docs)} comprehensive medical documents")
    print(f"   - {len(expanded_docs)} expanded knowledge documents")
    print(f"   - {len(pdf_docs)} PDF documents")
    print(f"   - {len(texts)} total text chunks")
    print(f"💾 Saved to: {DB_FAISS_PATH}")

if __name__ == "__main__":
    create_comprehensive_vector_db()
