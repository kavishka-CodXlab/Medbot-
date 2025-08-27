import kagglehub
from kagglehub import KaggleDatasetAdapter
import pandas as pd
import os

class HealthcareDatasetLoader:
    def __init__(self):
        self.dataset_name = "prasad22/healthcare-dataset"
        self.df = None
        
    def load_dataset(self, file_path=""):
        """
        Load the healthcare dataset from Kaggle
        
        Args:
            file_path (str): Specific file path within the dataset (optional)
            
        Returns:
            pandas.DataFrame: Loaded dataset
        """
        try:
            print(f"Loading dataset: {self.dataset_name}")
            
            # Load the latest version of the dataset
            self.df = kagglehub.load_dataset(
                KaggleDatasetAdapter.PANDAS,
                self.dataset_name,
                file_path,
            )
            
            print(f"Dataset loaded successfully!")
            print(f"Shape: {self.df.shape}")
            print(f"Columns: {list(self.df.columns)}")
            
            return self.df
            
        except Exception as e:
            print(f"Error loading dataset: {e}")
            return None
    
    def get_sample_data(self, n=5):
        """Get first n records from the dataset"""
        if self.df is not None:
            return self.df.head(n)
        return None
    
    def get_dataset_info(self):
        """Get basic information about the dataset"""
        if self.df is not None:
            info = {
                "shape": self.df.shape,
                "columns": list(self.df.columns),
                "dtypes": self.df.dtypes.to_dict(),
                "missing_values": self.df.isnull().sum().to_dict()
            }
            return info
        return None
    
    def save_to_json(self, filename="healthcare_data.json"):
        """Save the dataset to a JSON file"""
        if self.df is not None:
            self.df.to_json(filename, orient='records', indent=2)
            print(f"Dataset saved to {filename}")
            return True
        return False

# Example usage
if __name__ == "__main__":
    loader = HealthcareDatasetLoader()
    
    # Load the dataset
    df = loader.load_dataset()
    
    if df is not None:
        # Display sample data
        print("\nFirst 5 records:")
        print(loader.get_sample_data())
        
        # Display dataset info
        print("\nDataset Information:")
        info = loader.get_dataset_info()
        for key, value in info.items():
            print(f"{key}: {value}")
        
        # Save to JSON for further processing
        loader.save_to_json()
