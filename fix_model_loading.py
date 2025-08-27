#!/usr/bin/env python3
"""
Quick Fix for Model Loading Issues
Creates missing directories and checks model compatibility
"""

import shutil
import json
from pathlib import Path
import pickle

def fix_model_loading():
    """Fix common model loading issues"""
    print("🔧 Quick Fix for Model Loading Issues")
    print("=" * 50)
    
    # Create missing directories
    directories = [
        "extracted_medical_data",
        "trained_rag_models",
        "logs",
        "exports"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")
    
    # Check if we have any model files
    model_dir = Path("trained_rag_models")
    
    if model_dir.exists():
        # Look for any .pkl files
        pkl_files = list(model_dir.glob("*.pkl"))
        faiss_files = list(model_dir.glob("*.faiss"))
        
        if pkl_files:
            print(f"\n📦 Found {len(pkl_files)} model files:")
            for pkl_file in pkl_files:
                print(f"  - {pkl_file.name}")
        
        if faiss_files:
            print(f"🧠 Found {len(faiss_files)} FAISS index files:")
            for faiss_file in faiss_files:
                print(f"  - {faiss_file.name}")
        
        # Try to create a compatible model file
        if pkl_files and faiss_files:
            print(f"\n🔧 Creating compatible model file...")
            
            try:
                # Load the first available model
                with open(pkl_files[0], 'rb') as f:
                    model_data = pickle.load(f)
                
                # Create enhanced model file
                enhanced_model_path = model_dir / "enhanced_medical_rag_model.pkl"
                
                # Ensure we have the required fields
                if 'chunks' not in model_data:
                    model_data['chunks'] = []
                if 'embeddings' not in model_data:
                    model_data['embeddings'] = None
                
                # Save as enhanced model
                with open(enhanced_model_path, 'wb') as f:
                    pickle.dump(model_data, f)
                
                print(f"✅ Created compatible model: {enhanced_model_path}")
                
            except Exception as e:
                print(f"❌ Failed to create compatible model: {e}")
    
    print(f"\n🎯 Next Steps:")
    print("  1. Run: python check_model_status.py")
    print("  2. If model is ready: python rag_medical_chatbot.py")
    print("  3. If not ready: python enhanced_pdf_medical_extractor.py")

def main():
    """Main function"""
    try:
        fix_model_loading()
    except Exception as e:
        print(f"❌ Error during fix: {e}")

if __name__ == "__main__":
    main()
