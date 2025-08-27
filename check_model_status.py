#!/usr/bin/env python3
"""
Model Status Checker
Checks what model files are available and their status
"""

import json
import logging
from pathlib import Path
import pickle

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def check_model_status():
    """Check the status of available model files"""
    print("🔍 Medical Chatbot Model Status Checker")
    print("=" * 60)
    
    # Check different directories
    directories = [
        "extracted_medical_data",
        "trained_rag_models",
        "vectorstore"
    ]
    
    for directory in directories:
        dir_path = Path(directory)
        if dir_path.exists():
            print(f"\n📁 Directory: {directory}")
            files = list(dir_path.glob("*"))
            
            if not files:
                print("  (empty directory)")
            else:
                for file_path in files:
                    file_size = file_path.stat().st_size if file_path.is_file() else 0
                    if file_path.is_file():
                        print(f"  📄 {file_path.name} ({file_size:,} bytes)")
                    else:
                        print(f"  📁 {file_path.name}/")
        else:
            print(f"\n📁 Directory: {directory} (not found)")
    
    # Check specific model files
    print(f"\n🎯 Model File Status:")
    
    model_files = [
        "trained_rag_models/enhanced_medical_rag_model.pkl",
        "trained_rag_models/medical_vector_db.pkl",
        "trained_rag_models/enhanced_medical_index.faiss",
        "trained_rag_models/medical_index.faiss"
    ]
    
    for model_file in model_files:
        file_path = Path(model_file)
        if file_path.exists():
            file_size = file_path.stat().st_size
            print(f"  ✅ {model_file} ({file_size:,} bytes)")
        else:
            print(f"  ❌ {model_file} (not found)")
    
    # Check if we can load any model
    print(f"\n�� Model Loading Test:")
    
    for model_file in model_files:
        file_path = Path(model_file)
        if file_path.exists() and model_file.endswith('.pkl'):
            try:
                with open(file_path, 'rb') as f:
                    model_data = pickle.load(f)
                
                chunks_count = len(model_data.get('chunks', []))
                has_embeddings = 'embeddings' in model_data
                
                print(f"  ✅ {model_file} - Loadable")
                print(f"      Chunks: {chunks_count}")
                print(f"      Has embeddings: {has_embeddings}")
                
            except Exception as e:
                print(f"  ❌ {model_file} - Failed to load: {e}")
    
    print(f"\n💡 Recommendations:")
    
    # Check if we have the basic requirements
    has_pdf = Path("data/71763-gale-encyclopedia-of-medicine.-vol.-1.-2nd-ed.pdf").exists()
    has_extracted_data = Path("extracted_medical_data/medical_training_dataset.json").exists()
    
    if not has_pdf:
        print("  - Place the medical PDF in the data/ directory")
    
    if not has_extracted_data:
        print("  - Run the PDF extractor first: python enhanced_pdf_medical_extractor.py")
    
    if has_extracted_data and not Path("trained_rag_models/enhanced_medical_rag_model.pkl").exists():
        print("  - Run the RAG trainer: python rag_medical_chatbot_trainer.py")
    
    if Path("trained_rag_models/enhanced_medical_rag_model.pkl").exists():
        print("  - Model is ready! Run: python rag_medical_chatbot.py")

def main():
    """Main function"""
    try:
        check_model_status()
    except Exception as e:
        print(f"❌ Error during status check: {e}")
        logger.error(f"Status check error: {e}")

if __name__ == "__main__":
    main()
