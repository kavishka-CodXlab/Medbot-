#!/usr/bin/env python3
"""
Healthcare Dataset Training Script
This script allows you to train the medical chatbot on additional healthcare datasets
"""

import json
import os
from typing import Dict, List, Any

def load_healthcare_dataset(file_path: str) -> Dict[str, Any]:
    """Load healthcare dataset from various formats"""
    if file_path.endswith('.json'):
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    elif file_path.endswith('.txt'):
        with open(file_path, 'r', encoding='utf-8') as f:
            return {"content": f.read()}
    else:
        raise ValueError(f"Unsupported file format: {file_path}")

def create_medical_knowledge_entry(disease_name: str, data: Dict[str, Any]) -> Dict[str, Any]:
    """Create a standardized medical knowledge entry"""
    entry = {
        "description": data.get("description", f"Information about {disease_name}"),
        "types": data.get("types", []),
        "symptoms": data.get("symptoms", []),
        "risk_factors": data.get("risk_factors", []),
        "diagnosis": data.get("diagnosis", []),
        "treatment": data.get("treatment", []),
        "prevention": data.get("prevention", []),
        "complications": data.get("complications", []),
        "management": data.get("management", []),
        "prognosis": data.get("prognosis", ""),
        "epidemiology": data.get("epidemiology", ""),
        "research": data.get("research", [])
    }
    return entry

def expand_medical_knowledge_base(new_data: Dict[str, Any]) -> Dict[str, Any]:
    """Expand the existing medical knowledge base with new data"""
    
    # Base medical knowledge (you can expand this)
    base_knowledge = {
        "heart disease": {
            "description": "Heart disease encompasses various conditions affecting the heart and cardiovascular system.",
            "types": ["Coronary artery disease", "Heart failure", "Arrhythmias", "Valvular disease", "Cardiomyopathy"],
            "symptoms": ["Chest pain", "Shortness of breath", "Fatigue", "Swelling in legs", "Irregular heartbeat"],
            "risk_factors": ["High blood pressure", "High cholesterol", "Smoking", "Diabetes", "Obesity"],
            "treatment": ["Lifestyle changes", "Medications", "Angioplasty", "Bypass surgery"],
            "prevention": ["Regular checkups", "Exercise", "Healthy diet", "No smoking"]
        }
    }
    
    # Merge new data
    expanded_knowledge = {**base_knowledge, **new_data}
    
    return expanded_knowledge

def save_expanded_knowledge(knowledge_base: Dict[str, Any], output_file: str):
    """Save the expanded knowledge base to a file"""
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(knowledge_base, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Expanded knowledge base saved to: {output_file}")
    print(f"📊 Total diseases covered: {len(knowledge_base)}")

def create_training_data_from_text(text: str, disease_name: str) -> Dict[str, Any]:
    """Create training data from unstructured text"""
    # This is a simple example - you can implement more sophisticated parsing
    lines = text.split('\n')
    
    data = {
        "description": "",
        "symptoms": [],
        "treatment": [],
        "prevention": []
    }
    
    current_section = None
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        line_lower = line.lower()
        
        if "symptom" in line_lower or "sign" in line_lower:
            current_section = "symptoms"
        elif "treat" in line_lower or "cure" in line_lower or "medication" in line_lower:
            current_section = "treatment"
        elif "prevent" in line_lower or "avoid" in line_lower:
            current_section = "prevention"
        elif "description" in line_lower or "overview" in line_lower:
            current_section = "description"
        elif current_section and line.startswith(('•', '-', '*', '1.', '2.')):
            # Extract list items
            item = line.lstrip('•-* 1234567890.')
            if current_section == "symptoms":
                data["symptoms"].append(item)
            elif current_section == "treatment":
                data["treatment"].append(item)
            elif current_section == "prevention":
                data["prevention"].append(item)
        elif current_section == "description" and not data["description"]:
            data["description"] = line
    
    return data

def main():
    """Main training function"""
    print("🏥 Healthcare Dataset Training Script")
    print("=" * 50)
    
    # Example: Add new disease information
    new_diseases = {
        "multiple sclerosis": {
            "description": "Multiple sclerosis (MS) is a chronic autoimmune disease affecting the central nervous system.",
            "types": ["Relapsing-remitting MS", "Primary progressive MS", "Secondary progressive MS", "Progressive-relapsing MS"],
            "symptoms": ["Fatigue", "Vision problems", "Numbness or tingling", "Muscle weakness", "Coordination problems", "Cognitive changes"],
            "risk_factors": ["Age (20-50)", "Gender (more common in women)", "Family history", "Geography", "Vitamin D deficiency"],
            "diagnosis": ["MRI scan", "Lumbar puncture", "Evoked potential tests", "Blood tests"],
            "treatment": ["Disease-modifying medications", "Corticosteroids", "Physical therapy", "Occupational therapy", "Speech therapy"],
            "management": ["Regular monitoring", "Lifestyle modifications", "Support groups", "Stress management"],
            "prognosis": "MS is a lifelong condition, but treatments can help manage symptoms and slow progression."
        },
        
        "parkinson's disease": {
            "description": "Parkinson's disease is a progressive nervous system disorder affecting movement.",
            "symptoms": ["Tremors", "Slowed movement", "Rigid muscles", "Impaired posture and balance", "Loss of automatic movements", "Speech changes", "Writing changes"],
            "risk_factors": ["Age", "Heredity", "Gender (more common in men)", "Exposure to toxins", "Head injuries"],
            "diagnosis": ["Neurological examination", "Medical history", "Response to medication", "Brain imaging"],
            "treatment": ["Medications (Levodopa, Carbidopa)", "Deep brain stimulation", "Physical therapy", "Occupational therapy", "Speech therapy"],
            "management": ["Regular exercise", "Healthy diet", "Adequate sleep", "Stress reduction", "Support groups"]
        },
        
        "lupus": {
            "description": "Lupus is an autoimmune disease that can affect various parts of the body.",
            "types": ["Systemic lupus erythematosus (SLE)", "Cutaneous lupus", "Drug-induced lupus", "Neonatal lupus"],
            "symptoms": ["Fatigue", "Joint pain and swelling", "Skin rashes", "Fever", "Hair loss", "Mouth sores", "Chest pain", "Kidney problems"],
            "risk_factors": ["Gender (more common in women)", "Age (15-44)", "Family history", "Race/ethnicity", "Environmental factors"],
            "diagnosis": ["Blood tests", "Urine tests", "Biopsy", "Imaging tests"],
            "treatment": ["Nonsteroidal anti-inflammatory drugs", "Corticosteroids", "Antimalarial drugs", "Immunosuppressants", "Biologics"],
            "management": ["Sun protection", "Regular exercise", "Healthy diet", "Stress management", "Regular checkups"]
        }
    }
    
    # Expand the knowledge base
    expanded_knowledge = expand_medical_knowledge_base(new_diseases)
    
    # Save the expanded knowledge
    output_file = "expanded_medical_knowledge.json"
    save_expanded_knowledge(expanded_knowledge, output_file)
    
    # Create a Python file that can be imported
    python_output = "expanded_medical_knowledge.py"
    with open(python_output, 'w', encoding='utf-8') as f:
        f.write("# Expanded Medical Knowledge Base\n")
        f.write("# Generated by training script\n\n")
        f.write("EXPANDED_MEDICAL_KNOWLEDGE = ")
        f.write(json.dumps(expanded_knowledge, indent=2, ensure_ascii=False))
        f.write("\n")
    
    print(f"✅ Python knowledge base saved to: {python_output}")
    
    print("\n🎯 Training Complete!")
    print("You can now:")
    print("1. Import the expanded knowledge into your chatbot")
    print("2. Add more diseases manually")
    print("3. Parse additional healthcare datasets")
    print("4. Use the JSON file for other applications")

if __name__ == "__main__":
    main()
