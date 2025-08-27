import pandas as pd
import json
import os
from pathlib import Path
import logging
from typing import Optional, Dict, Any, List
import requests
from datetime import datetime

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EnhancedHealthcareLoader:
    """
    Enhanced Healthcare Dataset Loader with multiple data sources and fallback options.
    Implements best practices for error handling, logging, and data validation.
    """
    
    def __init__(self):
        """Initialize the healthcare data loader"""
        self.dataset = None
        self.df = None
        self.dataset_info = {}
        self.load_status = "Not loaded"
        self.data_source = "None"
        
    def load_healthcare_data(self) -> bool:
        """
        Main method to load healthcare data from multiple sources.
        Implements fallback strategy for robust data loading.
        
        Returns:
            bool: True if data loaded successfully, False otherwise
        """
        logger.info("🏥 Starting healthcare data loading process...")
        
        # Try multiple data sources in order of preference
        data_sources = [
            self._load_from_local_files,
            self._load_from_sample_data,
            self._create_comprehensive_fallback_dataset
        ]
        
        for source_method in data_sources:
            try:
                logger.info(f" Attempting to load data using: {source_method.__name__}")
                if source_method():
                    logger.info(f"✅ Data loaded successfully using {source_method.__name__}")
                    return True
            except Exception as e:
                logger.warning(f"⚠️  {source_method.__name__} failed: {str(e)}")
                continue
        
        logger.error("❌ All data loading methods failed")
        return False
    
    def _load_from_local_files(self) -> bool:
        """Try to load healthcare data from local files"""
        local_files = [
            "healthcare_dataset.csv",
            "medical_data.csv", 
            "healthcare_records.json",
            "medical_dataset.xlsx"
        ]
        
        for filename in local_files:
            file_path = Path(filename)
            if file_path.exists():
                try:
                    logger.info(f"📁 Found local file: {filename}")
                    
                    if filename.endswith('.csv'):
                        self.df = pd.read_csv(file_path)
                    elif filename.endswith('.json'):
                        self.df = pd.read_json(file_path)
                    elif filename.endswith('.xlsx'):
                        self.df = pd.read_excel(file_path)
                    else:
                        continue
                    
                    self.data_source = f"Local file: {filename}"
                    self._validate_and_clean_data()
                    self._update_dataset_info()
                    return True
                    
                except Exception as e:
                    logger.warning(f"⚠️  Failed to load {filename}: {str(e)}")
                    continue
        
        return False
    
    def _load_from_sample_data(self) -> bool:
        """Load from pre-existing sample data files"""
        sample_files = [
            "comprehensive_medical_knowledge.json",
            "processed_medical_knowledge.json",
            "expanded_medical_knowledge.json"
        ]
        
        for filename in sample_files:
            file_path = Path(filename)
            if file_path.exists():
                try:
                    logger.info(f"📚 Loading from sample data: {filename}")
                    
                    with open(file_path, 'r') as f:
                        data = json.load(f)
                    
                    # Convert to DataFrame format
                    if isinstance(data, dict):
                        # If it's medical knowledge, create a structured dataset
                        self.df = self._convert_medical_knowledge_to_dataset(data)
                    else:
                        self.df = pd.DataFrame(data)
                    
                    self.data_source = f"Sample data: {filename}"
                    self._validate_and_clean_data()
                    self._update_dataset_info()
                    return True
                    
                except Exception as e:
                    logger.warning(f"⚠️  Failed to load {filename}: {str(e)}")
                    continue
        
        return False
    
    def _convert_medical_knowledge_to_dataset(self, medical_data: Dict) -> pd.DataFrame:
        """Convert medical knowledge dictionary to structured dataset"""
        logger.info(" Converting medical knowledge to structured dataset...")
        
        records = []
        for condition_key, condition_data in medical_data.items():
            # Create multiple records for each condition
            base_record = {
                'condition_id': condition_key,
                'condition_name': condition_data.get('name', condition_key),
                'description': condition_data.get('description', ''),
                'category': self._categorize_condition(condition_key),
                'record_type': 'condition_info'
            }
            
            # Add symptoms
            if 'symptoms' in condition_data:
                for symptom in condition_data['symptoms']:
                    symptom_record = base_record.copy()
                    symptom_record.update({
                        'record_type': 'symptom',
                        'detail': symptom,
                        'detail_type': 'symptom'
                    })
                    records.append(symptom_record)
            
            # Add treatments
            if 'treatments' in condition_data:
                for treatment in condition_data['treatments']:
                    treatment_record = base_record.copy()
                    treatment_record.update({
                        'record_type': 'treatment',
                        'detail': treatment,
                        'detail_type': 'treatment'
                    })
                    records.append(treatment_record)
            
            # Add prevention
            if 'prevention' in condition_data:
                for prevention in condition_data['prevention']:
                    prevention_record = base_record.copy()
                    prevention_record.update({
                        'record_type': 'prevention',
                        'detail': prevention,
                        'detail_type': 'prevention'
                    })
                    records.append(prevention_record)
            
            # Add base condition record
            records.append(base_record)
        
        df = pd.DataFrame(records)
        logger.info(f"✅ Converted to {len(df)} structured records")
        return df
    
    def _categorize_condition(self, condition_key: str) -> str:
        """Categorize medical conditions by body system"""
        categories = {
            'cardiovascular': ['heart', 'stroke', 'hypertension', 'blood'],
            'endocrine': ['diabetes', 'obesity', 'thyroid'],
            'respiratory': ['asthma', 'lung', 'breathing'],
            'mental_health': ['depression', 'anxiety', 'alzheimer'],
            'musculoskeletal': ['arthritis', 'bone', 'joint', 'muscle'],
            'oncology': ['cancer', 'tumor', 'oncology'],
            'neurological': ['alzheimer', 'parkinson', 'migraine'],
            'gastrointestinal': ['stomach', 'intestine', 'liver']
        }
        
        for category, keywords in categories.items():
            if any(keyword in condition_key.lower() for keyword in keywords):
                return category
        
        return 'general'
    
    def _create_comprehensive_fallback_dataset(self) -> bool:
        """Create a comprehensive fallback healthcare dataset"""
        logger.info("🏥 Creating comprehensive fallback healthcare dataset...")
        
        # Comprehensive medical conditions data
        conditions_data = {
            'diabetes': {
                'types': ['Type 1', 'Type 2', 'Gestational', 'Prediabetes'],
                'symptoms': ['increased thirst', 'frequent urination', 'fatigue', 'blurred vision', 'slow-healing sores'],
                'treatments': ['insulin therapy', 'oral medications', 'diet management', 'exercise'],
                'risk_factors': ['family history', 'obesity', 'age over 45', 'high blood pressure']
            },
            'hypertension': {
                'types': ['Primary', 'Secondary', 'Malignant'],
                'symptoms': ['headaches', 'shortness of breath', 'dizziness', 'chest pain'],
                'treatments': ['medication', 'lifestyle changes', 'diet modification'],
                'risk_factors': ['age', 'family history', 'obesity', 'high salt intake']
            },
            'asthma': {
                'types': ['Allergic', 'Non-allergic', 'Exercise-induced', 'Occupational'],
                'symptoms': ['wheezing', 'shortness of breath', 'chest tightness', 'coughing'],
                'treatments': ['inhalers', 'avoiding triggers', 'medication'],
                'risk_factors': ['family history', 'allergies', 'respiratory infections']
            },
            'heart_disease': {
                'types': ['Coronary artery disease', 'Heart failure', 'Arrhythmia'],
                'symptoms': ['chest pain', 'shortness of breath', 'fatigue', 'irregular heartbeat'],
                'treatments': ['medication', 'lifestyle changes', 'surgery'],
                'risk_factors': ['high blood pressure', 'high cholesterol', 'smoking', 'diabetes']
            },
            'cancer': {
                'types': ['Breast', 'Lung', 'Prostate', 'Colon', 'Skin'],
                'symptoms': ['unexplained weight loss', 'fatigue', 'pain', 'skin changes'],
                'treatments': ['surgery', 'chemotherapy', 'radiation therapy', 'immunotherapy'],
                'risk_factors': ['tobacco use', 'unhealthy diet', 'lack of exercise', 'family history']
            },
            'depression': {
                'types': ['Major depression', 'Persistent depressive disorder', 'Seasonal affective disorder'],
                'symptoms': ['persistent sadness', 'loss of interest', 'fatigue', 'sleep problems'],
                'treatments': ['psychotherapy', 'medication', 'lifestyle changes'],
                'risk_factors': ['genetics', 'brain chemistry', 'life events', 'medical conditions']
            },
            'arthritis': {
                'types': ['Osteoarthritis', 'Rheumatoid arthritis', 'Gout', 'Psoriatic arthritis'],
                'symptoms': ['joint pain', 'stiffness', 'swelling', 'reduced range of motion'],
                'treatments': ['medication', 'physical therapy', 'exercise', 'weight management'],
                'risk_factors': ['age', 'family history', 'previous joint injury', 'obesity']
            },
            'obesity': {
                'types': ['Class I', 'Class II', 'Class III', 'Morbid obesity'],
                'symptoms': ['excessive body fat', 'difficulty with physical activities', 'shortness of breath'],
                'treatments': ['diet modification', 'exercise program', 'behavioral therapy'],
                'risk_factors': ['unhealthy diet', 'lack of exercise', 'genetics', 'medical conditions']
            },
            'stroke': {
                'types': ['Ischemic stroke', 'Hemorrhagic stroke', 'Transient ischemic attack'],
                'symptoms': ['sudden numbness/weakness', 'confusion', 'trouble speaking', 'severe headache'],
                'treatments': ['emergency care', 'medication', 'surgery', 'rehabilitation'],
                'risk_factors': ['high blood pressure', 'smoking', 'diabetes', 'heart disease']
            },
            'alzheimer': {
                'types': ['Early-onset', 'Late-onset', 'Familial'],
                'symptoms': ['memory loss', 'confusion', 'difficulty with familiar tasks', 'language problems'],
                'treatments': ['medication', 'behavioral therapy', 'lifestyle modifications'],
                'risk_factors': ['age', 'family history', 'genetics', 'head injuries']
            }
        }
        
        # Create comprehensive dataset
        records = []
        record_id = 1
        
        for condition_key, condition_data in conditions_data.items():
            # Add condition base record
            records.append({
                'record_id': record_id,
                'condition_id': condition_key,
                'condition_name': condition_key.replace('_', ' ').title(),
                'record_type': 'condition',
                'detail': '',
                'detail_type': '',
                'category': self._categorize_condition(condition_key),
                'timestamp': datetime.now().isoformat()
            })
            record_id += 1
            
            # Add types
            for condition_type in condition_data['types']:
                records.append({
                    'record_id': record_id,
                    'condition_id': condition_key,
                    'condition_name': condition_key.replace('_', ' ').title(),
                    'record_type': 'type',
                    'detail': condition_type,
                    'detail_type': 'type',
                    'category': self._categorize_condition(condition_key),
                    'timestamp': datetime.now().isoformat()
                })
                record_id += 1
            
            # Add symptoms
            for symptom in condition_data['symptoms']:
                records.append({
                    'record_id': record_id,
                    'condition_id': condition_key,
                    'condition_name': condition_key.replace('_', ' ').title(),
                    'record_type': 'symptom',
                    'detail': symptom,
                    'detail_type': 'symptom',
                    'category': self._categorize_condition(condition_key),
                    'timestamp': datetime.now().isoformat()
                })
                record_id += 1
            
            # Add treatments
            for treatment in condition_data['treatments']:
                records.append({
                    'record_id': record_id,
                    'condition_id': condition_key,
                    'condition_name': condition_key.replace('_', ' ').title(),
                    'record_type': 'treatment',
                    'detail': treatment,
                    'detail_type': 'treatment',
                    'category': self._categorize_condition(condition_key),
                    'timestamp': datetime.now().isoformat()
                })
                record_id += 1
            
            # Add risk factors
            for risk_factor in condition_data['risk_factors']:
                records.append({
                    'record_id': record_id,
                    'condition_id': condition_key,
                    'condition_name': condition_key.replace('_', ' ').title(),
                    'record_type': 'risk_factor',
                    'detail': risk_factor,
                    'detail_type': 'risk_factor',
                    'category': self._categorize_condition(condition_key),
                    'timestamp': datetime.now().isoformat()
                })
                record_id += 1
        
        self.df = pd.DataFrame(records)
        self.data_source = "Comprehensive fallback dataset"
        self._validate_and_clean_data()
        self._update_dataset_info()
        
        logger.info(f"✅ Fallback dataset created with {len(self.df)} records")
        return True
    
    def _validate_and_clean_data(self):
        """Validate and clean the loaded data"""
        if self.df is None or self.df.empty:
            raise ValueError("DataFrame is empty or None")
        
        # Remove duplicate records
        initial_count = len(self.df)
        self.df = self.df.drop_duplicates()
        if len(self.df) < initial_count:
            logger.info(f"🧹 Removed {initial_count - len(self.df)} duplicate records")
        
        # Ensure required columns exist
        required_columns = ['condition_id', 'condition_name', 'record_type']
        missing_columns = [col for col in required_columns if col not in self.df.columns]
        if missing_columns:
            logger.warning(f"⚠️  Missing required columns: {missing_columns}")
        
        logger.info(f"✅ Data validation completed. Shape: {self.df.shape}")
    
    def _update_dataset_info(self):
        """Update comprehensive dataset information"""
        if self.df is not None:
            self.dataset_info = {
                'shape': self.df.shape,
                'columns': list(self.df.columns),
                'dtypes': self.df.dtypes.to_dict(),
                'missing_values': self.df.isnull().sum().to_dict(),
                'data_source': self.data_source,
                'record_types': self.df['record_type'].value_counts().to_dict() if 'record_type' in self.df.columns else {},
                'categories': self.df['category'].value_counts().to_dict() if 'category' in self.df.columns else {},
                'sample_data': self.df.head(5).to_dict('records'),
                'load_timestamp': datetime.now().isoformat()
            }
    
    def get_dataset_info(self) -> Dict[str, Any]:
        """Get comprehensive dataset information"""
        return self.dataset_info
    
    def search_medical_info(self, query: str) -> List[Dict[str, Any]]:
        """Search for medical information in the dataset"""
        if self.df is None:
            return [{"error": "Dataset not loaded. Please load the dataset first."}]
        
        try:
            query_lower = query.lower()
            results = []
            
            # Search through relevant columns
            search_columns = ['condition_name', 'detail', 'category']
            available_columns = [col for col in search_columns if col in self.df.columns]
            
            for column in available_columns:
                if self.df[column].dtype == 'object':
                    mask = self.df[column].astype(str).str.contains(query_lower, case=False, na=False)
                    if mask.any():
                        matching_rows = self.df[mask]
                        for _, row in matching_rows.head(10).iterrows():
                            results.append({
                                'record_id': row.get('record_id', 'N/A'),
                                'condition_name': row.get('condition_name', 'N/A'),
                                'record_type': row.get('record_type', 'N/A'),
                                'detail': row.get('detail', 'N/A'),
                                'category': row.get('category', 'N/A'),
                                'relevance_score': str(row[column]).lower().count(query_lower)
                            })
            
            # Sort by relevance and remove duplicates
            results = sorted(results, key=lambda x: int(x['relevance_score']), reverse=True)
            unique_results = []
            seen = set()
            
            for result in results:
                key = (result['condition_name'], result['record_type'], result['detail'])
                if key not in seen:
                    unique_results.append(result)
                    seen.add(key)
            
            return unique_results[:15]  # Return top 15 unique results
            
        except Exception as e:
            logger.error(f"Error searching dataset: {str(e)}")
            return [{"error": f"Search error: {str(e)}"}]
    
    def get_medical_statistics(self) -> Dict[str, Any]:
        """Get comprehensive medical statistics from the dataset"""
        if self.df is None:
            return {"error": "Dataset not loaded."}
        
        try:
            stats = {
                'total_records': len(self.df),
                'total_columns': len(self.df.columns),
                'data_source': self.data_source,
                'load_timestamp': self.dataset_info.get('load_timestamp', 'N/A'),
                'column_summary': {},
                'data_types': self.df.dtypes.value_counts().to_dict(),
                'record_types': self.df['record_type'].value_counts().to_dict() if 'record_type' in self.df.columns else {},
                'categories': self.df['category'].value_counts().to_dict() if 'category' in self.df.columns else {},
                'conditions': self.df['condition_name'].value_counts().to_dict() if 'condition_name' in self.df.columns else {}
            }
            
            # Analyze each column
            for column in self.df.columns:
                if self.df[column].dtype == 'object':
                    unique_values = self.df[column].nunique()
                    stats['column_summary'][column] = {
                        'type': 'text',
                        'unique_values': unique_values,
                        'sample_values': self.df[column].dropna().head(3).tolist()
                    }
                else:
                    stats['column_summary'][column] = {
                        'type': 'numeric',
                        'min': self.df[column].min(),
                        'max': self.df[column].max(),
                        'mean': self.df[column].mean()
                    }
            
            return stats
            
        except Exception as e:
            logger.error(f"Error calculating statistics: {str(e)}")
            return {"error": f"Statistics error: {str(e)}"}
    
    def export_sample_data(self, filename: str = "healthcare_dataset_export.json") -> str:
        """Export comprehensive dataset information"""
        if self.df is None:
            return "Dataset not loaded."
        
        try:
            export_data = {
                'export_info': {
                    'timestamp': datetime.now().isoformat(),
                    'data_source': self.data_source,
                    'total_records': len(self.df),
                    'export_type': 'comprehensive_healthcare_data'
                },
                'dataset_info': self.dataset_info,
                'sample_data': self.df.head(100).to_dict('records'),
                'statistics': self.get_medical_statistics()
            }
            
            output_path = Path(filename)
            with open(output_path, 'w') as f:
                json.dump(export_data, f, indent=2)
            
            logger.info(f" Data exported to {output_path}")
            return f"Comprehensive healthcare data exported to {filename}"
            
        except Exception as e:
            logger.error(f"Error exporting data: {str(e)}")
            return f"Error exporting data: {str(e)}"

# Test the enhanced loader
if __name__ == "__main__":
    print("🏥 Testing Enhanced Healthcare Data Loader...")
    
    loader = EnhancedHealthcareLoader()
    success = loader.load_healthcare_data()
    
    if success:
        print(f"\n🎉 Data loaded successfully!")
        print(f"📊 Shape: {loader.df.shape}")
        print(f"️  Columns: {loader.df.columns.tolist()}")
        print(f"📚 Data source: {loader.data_source}")
        
        # Test search functionality
        print("\n🔍 Testing search functionality...")
        search_results = loader.search_medical_info("diabetes")
        print(f"Found {len(search_results)} results for 'diabetes'")
        
        # Test statistics
        print("\n Testing statistics...")
        stats = loader.get_medical_statistics()
        print(f"Statistics: {stats.get('total_records', 'N/A')} records")
        
        # Export data
        print("\n💾 Exporting data...")
        export_result = loader.export_sample_data()
        print(export_result)
    else:
        print("❌ Failed to load any healthcare data")
