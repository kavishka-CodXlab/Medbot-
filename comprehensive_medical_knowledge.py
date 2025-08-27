import json
from pathlib import Path

# Comprehensive medical knowledge base
COMPREHENSIVE_MEDICAL_KNOWLEDGE = {
    "diabetes": {
        "name": "Diabetes",
        "types": ["Type 1", "Type 2", "Gestational", "Prediabetes"],
        "description": "A chronic disease that affects how your body turns food into energy.",
        "symptoms": [
            "increased thirst", "frequent urination", "fatigue", "blurred vision",
            "slow-healing sores", "unexplained weight loss", "increased hunger",
            "numbness in hands/feet", "dry skin", "frequent infections"
        ],
        "treatments": [
            "insulin therapy", "oral medications", "diet management", "regular exercise",
            "blood sugar monitoring", "weight management", "stress management"
        ],
        "prevention": [
            "healthy diet", "regular exercise", "maintain healthy weight",
            "avoid smoking", "limit alcohol", "regular check-ups"
        ],
        "risk_factors": [
            "family history", "obesity", "sedentary lifestyle", "age over 45",
            "high blood pressure", "high cholesterol"
        ]
    },
    
    "hypertension": {
        "name": "Hypertension (High Blood Pressure)",
        "stages": ["Normal", "Elevated", "Stage 1", "Stage 2", "Crisis"],
        "description": "A condition where blood pressure is consistently elevated above normal levels.",
        "symptoms": [
            "headaches", "shortness of breath", "dizziness", "chest pain",
            "irregular heartbeat", "vision problems", "anxiety", "nosebleeds"
        ],
        "treatments": [
            "medication", "lifestyle changes", "diet modification", "stress reduction",
            "regular exercise", "weight management", "limit salt intake"
        ],
        "prevention": [
            "reduce salt intake", "exercise regularly", "quit smoking",
            "limit alcohol", "manage stress", "maintain healthy weight"
        ],
        "complications": [
            "heart disease", "stroke", "kidney disease", "eye damage",
            "metabolic syndrome", "memory problems"
        ]
    },
    
    "asthma": {
        "name": "Asthma",
        "types": ["Allergic", "Non-allergic", "Exercise-induced", "Occupational"],
        "description": "A condition that affects the airways in the lungs, causing inflammation and narrowing.",
        "symptoms": [
            "wheezing", "shortness of breath", "chest tightness", "coughing",
            "rapid breathing", "fatigue", "anxiety", "difficulty sleeping"
        ],
        "triggers": [
            "allergens", "exercise", "cold air", "respiratory infections",
            "stress", "air pollution", "certain medications"
        ],
        "treatments": [
            "inhalers", "avoiding triggers", "medication", "action plan",
            "regular check-ups", "peak flow monitoring"
        ],
        "prevention": [
            "avoid triggers", "use air purifiers", "regular cleaning",
            "vaccinations", "exercise regularly", "manage stress"
        ]
    },
    
    "heart_disease": {
        "name": "Heart Disease",
        "types": ["Coronary artery disease", "Heart failure", "Arrhythmia", "Valve disease"],
        "description": "Various conditions affecting the heart and blood vessels.",
        "symptoms": [
            "chest pain", "shortness of breath", "fatigue", "irregular heartbeat",
            "swelling in legs", "dizziness", "fainting", "nausea"
        ],
        "risk_factors": [
            "high blood pressure", "high cholesterol", "smoking", "diabetes",
            "obesity", "family history", "age", "stress"
        ],
        "treatments": [
            "medication", "lifestyle changes", "surgery", "cardiac rehabilitation",
            "diet modification", "exercise program", "stress management"
        ],
        "prevention": [
            "healthy diet", "regular exercise", "quit smoking", "manage stress",
            "regular check-ups", "maintain healthy weight"
        ]
    },
    
    "cancer": {
        "name": "Cancer",
        "common_types": ["Breast", "Lung", "Prostate", "Colon", "Skin"],
        "description": "A group of diseases characterized by uncontrolled cell growth.",
        "general_symptoms": [
            "unexplained weight loss", "fatigue", "pain", "skin changes",
            "changes in bowel/bladder habits", "unusual bleeding", "lumps"
        ],
        "risk_factors": [
            "tobacco use", "unhealthy diet", "lack of exercise", "excessive sun exposure",
            "family history", "age", "environmental factors"
        ],
        "treatments": [
            "surgery", "chemotherapy", "radiation therapy", "immunotherapy",
            "targeted therapy", "hormone therapy", "stem cell transplant"
        ],
        "prevention": [
            "avoid tobacco", "healthy diet", "regular exercise", "sun protection",
            "regular screenings", "vaccinations", "limit alcohol"
        ]
    },
    
    "depression": {
        "name": "Depression",
        "types": ["Major depression", "Persistent depressive disorder", "Seasonal affective disorder"],
        "description": "A mental health disorder characterized by persistent sadness and loss of interest.",
        "symptoms": [
            "persistent sadness", "loss of interest", "fatigue", "sleep problems",
            "appetite changes", "difficulty concentrating", "thoughts of death"
        ],
        "causes": [
            "genetics", "brain chemistry", "life events", "medical conditions",
            "medications", "substance abuse"
        ],
        "treatments": [
            "psychotherapy", "medication", "lifestyle changes", "support groups",
            "exercise", "mindfulness", "light therapy"
        ],
        "prevention": [
            "manage stress", "build relationships", "exercise regularly",
            "get enough sleep", "seek help early", "avoid alcohol/drugs"
        ]
    },
    
    "arthritis": {
        "name": "Arthritis",
        "types": ["Osteoarthritis", "Rheumatoid arthritis", "Gout", "Psoriatic arthritis"],
        "description": "Inflammation and stiffness of joints, causing pain and reduced mobility.",
        "symptoms": [
            "joint pain", "stiffness", "swelling", "reduced range of motion",
            "redness around joints", "warmth", "fatigue"
        ],
        "risk_factors": [
            "age", "family history", "previous joint injury", "obesity",
            "occupation", "sports activities"
        ],
        "treatments": [
            "medication", "physical therapy", "exercise", "weight management",
            "hot/cold therapy", "assistive devices", "surgery"
        ],
        "prevention": [
            "maintain healthy weight", "exercise regularly", "protect joints",
            "good posture", "healthy diet", "avoid repetitive stress"
        ]
    },
    
    "obesity": {
        "name": "Obesity",
        "bmi_categories": ["Overweight (25-29.9)", "Obesity Class I (30-34.9)", "Obesity Class II (35-39.9)", "Obesity Class III (≥40)"],
        "description": "A medical condition characterized by excessive body fat that may impair health.",
        "health_risks": [
            "heart disease", "diabetes", "high blood pressure", "sleep apnea",
            "joint problems", "certain cancers", "mental health issues"
        ],
        "causes": [
            "unhealthy diet", "lack of exercise", "genetics", "medical conditions",
            "medications", "stress", "lack of sleep"
        ],
        "treatments": [
            "diet modification", "exercise program", "behavioral therapy",
            "medication", "surgery", "support groups"
        ],
        "prevention": [
            "healthy eating", "regular exercise", "adequate sleep", "stress management",
            "regular check-ups", "portion control"
        ]
    },
    
    "stroke": {
        "name": "Stroke",
        "types": ["Ischemic stroke", "Hemorrhagic stroke", "Transient ischemic attack (TIA)"],
        "description": "A medical emergency where blood supply to part of the brain is interrupted.",
        "symptoms": [
            "sudden numbness/weakness", "confusion", "trouble speaking", "vision problems",
            "severe headache", "dizziness", "loss of balance", "difficulty walking"
        ],
        "risk_factors": [
            "high blood pressure", "smoking", "diabetes", "heart disease",
            "age", "family history", "previous stroke"
        ],
        "treatments": [
            "emergency care", "medication", "surgery", "rehabilitation",
            "lifestyle changes", "preventive medications"
        ],
        "prevention": [
            "control blood pressure", "quit smoking", "manage diabetes",
            "exercise regularly", "healthy diet", "limit alcohol"
        ]
    },
    
    "alzheimer": {
        "name": "Alzheimer's Disease",
        "stages": ["Preclinical", "Mild cognitive impairment", "Mild dementia", "Moderate dementia", "Severe dementia"],
        "description": "A progressive brain disorder that affects memory, thinking, and behavior.",
        "symptoms": [
            "memory loss", "confusion", "difficulty with familiar tasks",
            "language problems", "disorientation", "mood changes", "personality changes"
        ],
        "risk_factors": [
            "age", "family history", "genetics", "head injuries",
            "heart disease", "diabetes", "lifestyle factors"
        ],
        "treatments": [
            "medication", "behavioral therapy", "lifestyle modifications",
            "support services", "caregiver support", "clinical trials"
        ],
        "prevention": [
            "mental stimulation", "physical exercise", "social engagement",
            "healthy diet", "adequate sleep", "stress management"
        ]
    }
}

def get_condition_info(condition_name):
    """Get information about a specific medical condition"""
    condition_name_lower = condition_name.lower()
    
    # Direct match
    if condition_name_lower in COMPREHENSIVE_MEDICAL_KNOWLEDGE:
        return COMPREHENSIVE_MEDICAL_KNOWLEDGE[condition_name_lower]
    
    # Partial match
    for key, value in COMPREHENSIVE_MEDICAL_KNOWLEDGE.items():
        if condition_name_lower in key or condition_name_lower in value['name'].lower():
            return value
    
    return None

def search_medical_conditions(query):
    """Search for medical conditions based on query"""
    query_lower = query.lower()
    results = []
    
    for key, value in COMPREHENSIVE_MEDICAL_KNOWLEDGE.items():
        # Search in name, description, symptoms, treatments
        searchable_text = f"{value['name']} {value['description']} {' '.join(value.get('symptoms', []))} {' '.join(value.get('treatments', []))}"
        
        if query_lower in searchable_text.lower():
            results.append({
                'condition': key,
                'name': value['name'],
                'description': value['description'],
                'relevance_score': searchable_text.lower().count(query_lower)
            })
    
    # Sort by relevance
    results.sort(key=lambda x: x['relevance_score'], reverse=True)
    return results

def get_all_conditions():
    """Get list of all available medical conditions"""
    return [{'key': key, 'name': value['name'], 'description': value['description']} 
            for key, value in COMPREHENSIVE_MEDICAL_KNOWLEDGE.items()]

def export_medical_knowledge():
    """Export medical knowledge to JSON file"""
    output_file = Path("comprehensive_medical_knowledge.json")
    
    with open(output_file, 'w') as f:
        json.dump(COMPREHENSIVE_MEDICAL_KNOWLEDGE, f, indent=2)
    
    return f"Medical knowledge exported to {output_file}"

if __name__ == "__main__":
    # Test the functions
    print("🏥 Comprehensive Medical Knowledge Base")
    print(f"📚 Total conditions: {len(COMPREHENSIVE_MEDICAL_KNOWLEDGE)}")
    
    # Test search
    search_results = search_medical_conditions("diabetes")
    print(f"�� Search results for 'diabetes': {len(search_results)}")
    
    # Export knowledge
    export_result = export_medical_knowledge()
    print(f"�� {export_result}")
