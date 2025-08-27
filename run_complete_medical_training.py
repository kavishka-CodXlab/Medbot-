#!/usr/bin/env python3
"""
Complete Enhanced Medical Chatbot Training Pipeline
Runs the entire enhanced process from PDF extraction to RAG training
"""

import subprocess
import sys
import logging
from pathlib import Path
import time
import json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('complete_training_pipeline.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def run_command(command: str, description: str, timeout: int = 300) -> bool:
    """Run a command with timeout and return success status"""
    print(f"\n🔄 {description}")
    print(f"Command: {command}")
    print(f"Timeout: {timeout} seconds")
    
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            check=True, 
            capture_output=True, 
            text=True,
            timeout=timeout
        )
        print("✅ Command completed successfully")
        if result.stdout.strip():
            print(f"Output: {result.stdout.strip()}")
        return True
        
    except subprocess.TimeoutExpired:
        print(f"⏰ Command timed out after {timeout} seconds")
        return False
    except subprocess.CalledProcessError as e:
        print(f"❌ Command failed with error code {e.returncode}")
        if e.stderr.strip():
            print(f"Error output: {e.stderr.strip()}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def check_dependencies() -> bool:
    """Check if required dependencies are available"""
    print("🔍 Checking dependencies...")
    
    required_packages = [
        'torch', 'transformers', 'sentence_transformers', 'faiss-cpu',
        'PyMuPDF', 'spacy', 'numpy', 'pandas', 'scikit-learn'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {', '.join(missing_packages)}")
        return False
    
    print("✅ All required packages are available")
    return True

def check_files() -> bool:
    """Check if required files exist"""
    print("🔍 Checking required files...")
    
    required_files = [
        "data/71763-gale-encyclopedia-of-medicine.-vol.-1.-2nd-ed.pdf"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    if missing_files:
        print(f"❌ Missing files: {', '.join(missing_files)}")
        return False
    
    print("✅ All required files are available")
    return True

def create_directories():
    """Create necessary directories"""
    directories = [
        "extracted_medical_data",
        "trained_rag_models",
        "logs",
        "exports"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f" Created directory: {directory}")

def main():
    """Run the complete enhanced medical training pipeline"""
    print("🏥 Complete Enhanced Medical Chatbot Training Pipeline")
    print("=" * 80)
    
    start_time = time.time()
    
    try:
        # Pre-flight checks
        print(" Step 0: Pre-flight Checks")
        if not check_dependencies():
            print("❌ Dependency check failed. Please install required packages.")
            return False
        
        if not check_files():
            print("❌ File check failed. Please ensure all required files are present.")
            return False
        
        create_directories()
        print("✅ Pre-flight checks completed")
        
        # Step 1: Install additional dependencies
        print("\n Step 1: Installing Additional Dependencies")
        if not run_command("pip install -r requirements_rag.txt", "Installing RAG dependencies", 600):
            print("❌ Dependency installation failed")
            return False
        
        # Step 2: Download spaCy model
        print("\n🧠 Step 2: Downloading NLP Models")
        if not run_command("python -m spacy download en_core_web_sm", "Downloading spaCy English model", 300):
            print("❌ spaCy model download failed")
            return False
        
        # Step 3: Enhanced PDF Extraction
        print("\n📖 Step 3: Enhanced PDF Data Extraction and Structuring")
        if not run_command("python enhanced_pdf_medical_extractor.py", "Running enhanced PDF extractor", 1800):
            print("❌ Enhanced PDF extraction failed")
            return False
        
        # Step 4: Enhanced RAG Training
        print("\n Step 4: Enhanced RAG Model Training")
        if not run_command("python rag_medical_chatbot_trainer.py", "Running enhanced RAG trainer", 3600):
            print("❌ Enhanced RAG training failed")
            return False
        
        # Step 5: Test Enhanced Chatbot
        print("\n💬 Step 5: Testing Enhanced Medical Chatbot")
        print("Starting interactive chatbot session...")
        print("Type 'quit' to exit the test session")
        
        if not run_command("python rag_medical_chatbot.py", "Testing enhanced chatbot", 300):
            print("❌ Enhanced chatbot testing failed")
            return False
        
        # Calculate total time
        total_time = time.time() - start_time
        
        # Final summary
        print("\n" + "=" * 80)
        print("🎉 COMPLETE ENHANCED MEDICAL CHATBOT TRAINING SUCCESSFUL!")
        print("=" * 80)
        print(f"⏱️ Total Pipeline Time: {total_time:.2f} seconds ({total_time/60:.1f} minutes)")
        
        print(f"\n📁 Generated Files:")
        print("  - extracted_medical_data/structured_medical_entries.json")
        print("  - extracted_medical_data/medical_training_dataset.json")
        print("  - extracted_medical_data/extraction_report.json")
        print("  - trained_rag_models/enhanced_medical_rag_model.pkl")
        print("  - trained_rag_models/enhanced_medical_index.faiss")
        print("  - trained_rag_models/enhanced_medical_prompt_template.txt")
        print("  - trained_rag_models/enhanced_training_report.json")
        
        print(f"\n🎯 Your enhanced medical chatbot is now ready!")
        print("Run 'python rag_medical_chatbot.py' to start chatting")
        
        print(f"\n🚀 Enhanced Features Available:")
        print("  - Advanced PDF extraction with quality filtering")
        print("  - Intelligent chunk creation and optimization")
        print("  - Multi-model embedding support")
        print("  - Advanced safety monitoring and alerts")
        print("  - Context-aware conversation management")
        print("  - Performance tracking and optimization")
        print("  - Comprehensive training reports and analytics")
        
        print(f"\n⚠️ IMPORTANT REMINDERS:")
        print("  - This is for educational purposes only")
        print("  - Always consult healthcare professionals for medical advice")
        print("  - The information is based on the provided PDF source")
        print("  - Keep the system updated with current medical knowledge")
        print("  - Monitor system performance and safety alerts")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Pipeline failed with unexpected error: {e}")
        logger.error(f"Pipeline execution error: {e}")
        return False

if __name__ == "__main__":
    success = main()
    
    if success:
        print("\n Pipeline completed successfully!")
        sys.exit(0)
    else:
        print("\n❌ Pipeline failed!")
        sys.exit(1)
