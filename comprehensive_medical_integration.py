#!/usr/bin/env python3
"""
Comprehensive Medical Integration System
Integrates data scraping, model training, and chatbot enhancement
"""

import os
import sys
from pathlib import Path
import logging
from datetime import datetime
import json

# Import our custom modules
from enhanced_global_data_scraper import GlobalMedicalDataScraper
from enhanced_medical_model_trainer import EnhancedMedicalModelTrainer

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class ComprehensiveMedicalIntegration:
    """
    Comprehensive system that integrates data scraping, model training, and chatbot enhancement
    """
    
    def __init__(self, project_root: str = "."):
        self.project_root = Path(project_root)
        self.cache_dir = self.project_root / "cache"
        self.models_dir = self.project_root / "trained_models"
        self.data_dir = self.project_root / "data"
        
        # Create necessary directories
        self.cache_dir.mkdir(exist_ok=True)
        self.models_dir.mkdir(exist_ok=True)
        self.data_dir.mkdir(exist_ok=True)
        
        # Initialize components
        self.data_scraper = None
        self.model_trainer = None
        self.trained_model = None
        
    def setup_environment(self):
        """Set up the environment for medical data processing"""
        logger.info("Setting up medical data processing environment...")
        
        # Check Python version
        if sys.version_info < (3, 8):
            logger.error("Python 3.8+ required")
            return False
        
        # Check required packages
        required_packages = [
            'requests', 'pandas', 'numpy', 'scikit-learn', 
            'sqlite3', 'pickle', 'json', 'pathlib'
        ]
        
        missing_packages = []
        for package in required_packages:
            try:
                __import__(package)
            except ImportError:
                missing_packages.append(package)
        
        if missing_packages:
            logger.error(f"Missing required packages: {missing_packages}")
            logger.info("Install with: pip install " + " ".join(missing_packages))
            return False
        
        logger.info("Environment setup completed successfully")
        return True
    
    def run_comprehensive_data_collection(self, diseases: list = None):
        """
        Run comprehensive data collection from multiple sources
        """
        if diseases is None:
            diseases = [
                "diabetes", "hypertension", "heart disease", "cancer", "asthma",
                "depression", "HIV/AIDS", "malaria", "tuberculosis", "stroke",
                "obesity", "arthritis", "epilepsy", "multiple sclerosis", "parkinson's disease"
            ]
        
        logger.info("Starting comprehensive data collection...")
        
        try:
            # Initialize data scraper
            self.data_scraper = GlobalMedicalDataScraper(
                cache_dir=str(self.cache_dir),
                db_path=str(self.cache_dir / "medical_data.db")
            )
            
            # Generate comprehensive report
            report = self.data_scraper.generate_comprehensive_report(diseases)
            
            # Export data for training
            export_path = self.data_scraper.export_data_for_training()
            
            if export_path:
                logger.info(f"Data exported for training: {export_path}")
                return export_path
            else:
                logger.error("Failed to export data for training")
                return None
                
        except Exception as e:
            logger.error(f"Data collection failed: {e}")
            return None
    
    def train_comprehensive_model(self, data_path: str):
        """
        Train comprehensive medical model using collected data
        """
        logger.info("Starting comprehensive model training...")
        
        try:
            # Initialize model trainer
            self.model_trainer = EnhancedMedicalModelTrainer(
                data_path=data_path,
                model_dir=str(self.models_dir)
            )
            
            # Create comprehensive model
            comprehensive_model = self.model_trainer.create_comprehensive_model()
            
            # Save the model
            model_path = self.model_trainer.save_model(comprehensive_model)
            
            if model_path:
                self.trained_model = comprehensive_model
                logger.info(f"Model training completed: {model_path}")
                return model_path
            else:
                logger.error("Failed to save trained model")
                return None
                
        except Exception as e:
            logger.error(f"Model training failed: {e}")
            return None
    
    def evaluate_system_performance(self):
        """
        Evaluate the overall system performance
        """
        if not self.trained_model:
            logger.error("No trained model available for evaluation")
            return None
        
        logger.info("Evaluating system performance...")
        
        try:
            evaluation = self.model_trainer.evaluate_model_performance(self.trained_model)
            
            # Save evaluation report
            eval_path = self.cache_dir / f"system_evaluation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(eval_path, 'w') as f:
                json.dump(evaluation, f, indent=2)
            
            logger.info(f"Evaluation report saved: {eval_path}")
            return evaluation
            
        except Exception as e:
            logger.error(f"Performance evaluation failed: {e}")
            return None
    
    def generate_integration_report(self):
        """
        Generate comprehensive integration report
        """
        logger.info("Generating integration report...")
        
        report = {
            'integration_date': datetime.now().isoformat(),
            'system_status': 'completed',
            'components': {
                'data_scraper': 'initialized' if self.data_scraper else 'not_initialized',
                'model_trainer': 'initialized' if self.model_trainer else 'not_initialized',
                'trained_model': 'available' if self.trained_model else 'not_available'
            },
            'data_sources': ['WHO GHO', 'CDC WONDER', 'PubMed', 'World Bank'],
            'model_components': ['disease_classifier', 'symptom_analyzer', 'treatment_recommender'],
            'next_steps': [
                'Integrate trained model with medical chatbot',
                'Test system with real medical queries',
                'Set up automated data updates',
                'Monitor model performance',
                'Implement user feedback loop'
            ]
        }
        
        # Save integration report
        report_path = self.cache_dir / f"integration_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        logger.info(f"Integration report saved: {report_path}")
        return report
    
    def run_complete_pipeline(self, diseases: list = None):
        """
        Run the complete medical data integration pipeline
        """
        logger.info("🚀 Starting Complete Medical Data Integration Pipeline")
        print("=" * 60)
        
        # Step 1: Environment Setup
        print("📋 Step 1: Environment Setup")
        if not self.setup_environment():
            logger.error("Environment setup failed")
            return False
        print("✅ Environment setup completed")
        
        # Step 2: Data Collection
        print("\n📊 Step 2: Comprehensive Data Collection")
        data_path = self.run_comprehensive_data_collection(diseases)
        if not data_path:
            logger.error("Data collection failed")
            return False
        print("✅ Data collection completed")
        
        # Step 3: Model Training
        print("\n🤖 Step 3: Comprehensive Model Training")
        model_path = self.train_comprehensive_model(data_path)
        if not model_path:
            logger.error("Model training failed")
            return False
        print("✅ Model training completed")
        
        # Step 4: Performance Evaluation
        print("\n📈 Step 4: System Performance Evaluation")
        evaluation = self.evaluate_system_performance()
        if not evaluation:
            logger.error("Performance evaluation failed")
            return False
        print("✅ Performance evaluation completed")
        
        # Step 5: Integration Report
        print("\n📝 Step 5: Integration Report Generation")
        integration_report = self.generate_integration_report()
        print("✅ Integration report generated")
        
        # Final Summary
        print("\n" + "=" * 60)
        print("🎉 COMPLETE MEDICAL DATA INTEGRATION PIPELINE SUCCESSFUL!")
        print("=" * 60)
        
        print(f"\n�� System Summary:")
        print(f"  - Data Sources: {len(integration_report['data_sources'])}")
        print(f"  - Model Components: {len(integration_report['model_components'])}")
        print(f"  - Overall Score: {evaluation.get('overall_score', 'N/A')}")
        
        print(f"\n📁 Generated Files:")
        print(f"  - Enhanced Dataset: {data_path}")
        print(f"  - Trained Model: {model_path}")
        print(f"  - Integration Report: {self.cache_dir}/integration_report_*.json")
        
        print(f"\n🎯 Next Steps:")
        for i, step in enumerate(integration_report['next_steps'], 1):
            print(f"  {i}. {step}")
        
        return True

def main():
    """Main function to run the comprehensive medical integration"""
    print("🏥 Comprehensive Medical Data Integration System")
    print("=" * 60)
    
    # Initialize integration system
    integration_system = ComprehensiveMedicalIntegration()
    
    # Define target diseases for analysis
    target_diseases = [
        "diabetes", "hypertension", "heart disease", "cancer", "asthma",
        "depression", "HIV/AIDS", "malaria", "tuberculosis", "stroke",
        "obesity", "arthritis", "epilepsy", "multiple sclerosis", "parkinson's disease"
    ]
    
    print(f"Target diseases: {len(target_diseases)} diseases")
    print(f"Data sources: WHO GHO, CDC WONDER, PubMed, World Bank")
    print(f"Model components: Disease Classifier, Symptom Analyzer, Treatment Recommender")
    
    print("\nStarting complete integration pipeline...")
    
    try:
        # Run complete pipeline
        success = integration_system.run_complete_pipeline(target_diseases)
        
        if success:
            print("\n🎯 Integration completed successfully!")
            print("Your medical chatbot is now enhanced with comprehensive global data!")
        else:
            print("\n❌ Integration failed. Check logs for details.")
            
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        logger.error(f"Main execution error: {e}")

if __name__ == "__main__":
    main()
