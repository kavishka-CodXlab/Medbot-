"""
Global Medical Knowledge Base
Comprehensive medical information from reliable sources
"""

GLOBAL_MEDICAL_KNOWLEDGE = {
    "diseases": {
        "hypertension": {
            "name": "Hypertension (High Blood Pressure)",
            "medical_name": "Essential Hypertension",
            "icd10_code": "I10",
            "description": "A chronic medical condition characterized by elevated blood pressure in the arteries.",
            "symptoms": [
                "headaches",
                "shortness of breath",
                "dizziness",
                "chest pain",
                "irregular heartbeat",
                "vision problems",
                "nosebleeds"
            ],
            "risk_factors": [
                "age (over 65)",
                "family history",
                "obesity",
                "lack of exercise",
                "high salt diet",
                "alcohol consumption",
                "stress",
                "sleep apnea"
            ],
            "diagnosis": [
                "blood pressure measurement",
                "ambulatory monitoring",
                "blood tests",
                "urine tests",
                "electrocardiogram (ECG)"
            ],
            "treatments": [
                "lifestyle modifications",
                "ACE inhibitors",
                "calcium channel blockers",
                "diuretics",
                "beta-blockers",
                "angiotensin receptor blockers"
            ],
            "prevention": [
                "maintain healthy weight",
                "regular exercise (150 minutes/week)",
                "reduce salt intake",
                "limit alcohol",
                "quit smoking",
                "manage stress",
                "healthy diet (DASH diet)"
            ],
            "complications": [
                "heart disease",
                "stroke",
                "kidney disease",
                "eye damage",
                "metabolic syndrome",
                "memory problems"
            ],
            "related_drugs": ["lisinopril", "amlodipine", "hydrochlorothiazide", "metoprolol"],
            "sources": ["WHO", "CDC", "American Heart Association", "Mayo Clinic"],
            "severity_levels": {
                "normal": "<120/80 mmHg",
                "elevated": "120-129/<80 mmHg",
                "stage1": "130-139/80-89 mmHg",
                "stage2": "≥140/≥90 mmHg",
                "crisis": ">180/>120 mmHg"
            }
        },
        
        "diabetes_mellitus_type2": {
            "name": "Type 2 Diabetes Mellitus",
            "medical_name": "Non-Insulin Dependent Diabetes Mellitus",
            "icd10_code": "E11",
            "description": "A chronic metabolic disorder characterized by high blood sugar, insulin resistance, and relative lack of insulin.",
            "symptoms": [
                "increased thirst",
                "frequent urination",
                "increased hunger",
                "unintended weight loss",
                "fatigue",
                "blurred vision",
                "slow-healing sores",
                "frequent infections"
            ],
            "risk_factors": [
                "family history",
                "obesity",
                "physical inactivity",
                "poor diet",
                "age (over 45)",
                "gestational diabetes history",
                "polycystic ovary syndrome"
            ],
            "diagnosis": [
                "fasting blood glucose test",
                "oral glucose tolerance test",
                "HbA1c test",
                "random blood glucose test"
            ],
            "treatments": [
                "lifestyle modifications",
                "metformin",
                "sulfonylureas",
                "DPP-4 inhibitors",
                "GLP-1 receptor agonists",
                "insulin therapy"
            ],
            "prevention": [
                "maintain healthy weight",
                "regular physical activity",
                "healthy diet",
                "avoid tobacco",
                "limit alcohol",
                "regular checkups"
            ],
            "complications": [
                "cardiovascular disease",
                "kidney disease",
                "eye damage",
                "nerve damage",
                "foot problems",
                "skin conditions"
            ],
            "related_drugs": ["metformin", "glipizide", "sitagliptin", "insulin"],
            "sources": ["WHO", "CDC", "American Diabetes Association", "International Diabetes Federation"],
            "blood_glucose_targets": {
                "fasting": "80-130 mg/dL",
                "postprandial": "<180 mg/dL",
                "HbA1c": "<7.0%"
            }
        },
        
        "asthma": {
            "name": "Asthma",
            "medical_name": "Bronchial Asthma",
            "icd10_code": "J45",
            "description": "A chronic inflammatory disease of the airways characterized by variable and recurring symptoms, reversible airflow obstruction, and bronchospasm.",
            "symptoms": [
                "wheezing",
                "shortness of breath",
                "chest tightness",
                "coughing (especially at night)",
                "rapid breathing",
                "difficulty speaking"
            ],
            "triggers": [
                "allergens (pollen, dust mites)",
                "respiratory infections",
                "exercise",
                "cold air",
                "air pollution",
                "stress",
                "medications (aspirin, NSAIDs)"
            ],
            "diagnosis": [
                "medical history",
                "physical examination",
                "spirometry",
                "peak flow measurement",
                "bronchoprovocation tests",
                "allergy testing"
            ],
            "treatments": [
                "short-acting beta agonists (SABAs)",
                "inhaled corticosteroids",
                "long-acting beta agonists (LABAs)",
                "leukotriene modifiers",
                "theophylline",
                "biologic therapies"
            ],
            "prevention": [
                "avoid known triggers",
                "use air purifiers",
                "regular cleaning",
                "vaccination",
                "action plan",
                "regular monitoring"
            ],
            "complications": [
                "severe asthma attacks",
                "respiratory failure",
                "pneumonia",
                "sleep problems",
                "reduced quality of life"
            ],
            "related_drugs": ["albuterol", "fluticasone", "montelukast", "prednisone"],
            "sources": ["WHO", "CDC", "Global Initiative for Asthma", "American Lung Association"],
            "asthma_control_levels": {
                "well_controlled": "Symptoms ≤2 days/week, no interference with activities",
                "not_well_controlled": "Symptoms >2 days/week, some interference with activities",
                "very_poorly_controlled": "Symptoms throughout the day, extreme interference with activities"
            }
        }
    },
    
    "drugs": {
        "lisinopril": {
            "name": "Lisinopril",
            "generic_name": "Lisinopril",
            "brand_names": ["Zestril", "Prinivil"],
            "drug_class": "ACE Inhibitor",
            "mechanism_of_action": "Inhibits angiotensin-converting enzyme, reducing angiotensin II production and aldosterone secretion",
            "uses": [
                "hypertension",
                "heart failure",
                "post-myocardial infarction",
                "diabetic nephropathy"
            ],
            "dosage_forms": ["tablet", "oral solution"],
            "strengths": ["2.5mg", "5mg", "10mg", "20mg", "30mg", "40mg"],
            "side_effects": [
                "dry cough",
                "dizziness",
                "fatigue",
                "headache",
                "nausea",
                "diarrhea",
                "low blood pressure"
            ],
            "serious_side_effects": [
                "angioedema",
                "liver problems",
                "high potassium levels",
                "kidney problems",
                "birth defects"
            ],
            "contraindications": [
                "pregnancy",
                "angioedema history",
                "bilateral renal artery stenosis",
                "allergy to ACE inhibitors"
            ],
            "drug_interactions": [
                "lithium",
                "nonsteroidal anti-inflammatory drugs",
                "potassium supplements",
                "diuretics"
            ],
            "monitoring": [
                "blood pressure",
                "kidney function",
                "potassium levels",
                "liver function"
            ],
            "sources": ["FDA", "WHO", "Micromedex", "Lexicomp"],
            "pregnancy_category": "D",
            "half_life": "12 hours"
        },
        
        "metformin": {
            "name": "Metformin",
            "generic_name": "Metformin Hydrochloride",
            "brand_names": ["Glucophage", "Fortamet", "Glumetza"],
            "drug_class": "Biguanide",
            "mechanism_of_action": "Decreases hepatic glucose production and increases insulin sensitivity",
            "uses": [
                "type 2 diabetes mellitus",
                "polycystic ovary syndrome",
                "prediabetes",
                "gestational diabetes"
            ],
            "dosage_forms": ["tablet", "extended-release tablet", "oral solution"],
            "strengths": ["500mg", "850mg", "1000mg"],
            "side_effects": [
                "nausea",
                "diarrhea",
                "stomach upset",
                "metallic taste",
                "loss of appetite"
            ],
            "serious_side_effects": [
                "lactic acidosis",
                "vitamin B12 deficiency",
                "liver problems",
                "kidney problems"
            ],
            "contraindications": [
                "severe kidney disease",
                "metabolic acidosis",
                "heart failure",
                "alcohol abuse"
            ],
            "drug_interactions": [
                "alcohol",
                "diuretics",
                "corticosteroids",
                "estrogen"
            ],
            "monitoring": [
                "blood glucose",
                "kidney function",
                "vitamin B12 levels",
                "liver function"
            ],
            "sources": ["FDA", "WHO", "American Diabetes Association", "Micromedex"],
            "pregnancy_category": "B",
            "half_life": "6.2 hours"
        }
    },
    
    "symptoms": {
        "chest_pain": {
            "name": "Chest Pain",
            "description": "Pain or discomfort in the chest area",
            "possible_causes": [
                "angina",
                "heart attack",
                "gastroesophageal reflux disease (GERD)",
                "pneumonia",
                "pleurisy",
                "costochondritis",
                "anxiety"
            ],
            "urgent_symptoms": [
                "severe chest pain",
                "pain radiating to arm, jaw, or back",
                "shortness of breath",
                "sweating",
                "nausea",
                "lightheadedness"
            ],
            "when_to_seek_emergency": "Immediate medical attention if chest pain is severe, crushing, or accompanied by other heart attack symptoms",
            "diagnostic_tests": [
                "electrocardiogram (ECG)",
                "chest X-ray",
                "blood tests",
                "stress test",
                "coronary angiography"
            ],
            "sources": ["American Heart Association", "Mayo Clinic", "CDC"]
        },
        
        "shortness_of_breath": {
            "name": "Shortness of Breath (Dyspnea)",
            "description": "Difficulty breathing or feeling like you can't get enough air",
            "possible_causes": [
                "asthma",
                "chronic obstructive pulmonary disease (COPD)",
                "pneumonia",
                "heart failure",
                "anxiety",
                "anemia",
                "obesity"
            ],
            "urgent_symptoms": [
                "sudden onset",
                "severe difficulty breathing",
                "chest pain",
                "blue lips or fingernails",
                "confusion"
            ],
            "when_to_seek_emergency": "Immediate medical attention if shortness of breath is sudden, severe, or accompanied by chest pain",
            "diagnostic_tests": [
                "pulse oximetry",
                "chest X-ray",
                "spirometry",
                "blood tests",
                "echocardiogram"
            ],
            "sources": ["American Lung Association", "Mayo Clinic", "CDC"]
        }
    },
    
    "prevention": {
        "cardiovascular_disease": {
            "name": "Cardiovascular Disease Prevention",
            "description": "Strategies to prevent heart disease and stroke",
            "lifestyle_modifications": [
                "quit smoking",
                "maintain healthy weight",
                "regular exercise (150 minutes/week)",
                "healthy diet (DASH or Mediterranean)",
                "limit alcohol consumption",
                "manage stress"
            ],
            "dietary_recommendations": [
                "fruits and vegetables (5+ servings/day)",
                "whole grains",
                "lean proteins",
                "healthy fats (olive oil, nuts)",
                "limit sodium (<2,300mg/day)",
                "limit saturated and trans fats"
            ],
            "screening_recommendations": [
                "blood pressure (annually)",
                "cholesterol (every 4-6 years)",
                "blood glucose (every 3 years after 45)",
                "body mass index (annually)"
            ],
            "risk_factor_management": [
                "control hypertension",
                "manage diabetes",
                "treat high cholesterol",
                "address sleep apnea"
            ],
            "sources": ["American Heart Association", "CDC", "WHO", "USPSTF"]
        },
        
        "cancer": {
            "name": "Cancer Prevention",
            "description": "Evidence-based strategies to reduce cancer risk",
            "lifestyle_modifications": [
                "avoid tobacco products",
                "limit alcohol consumption",
                "maintain healthy weight",
                "regular physical activity",
                "protect against UV radiation",
                "practice safe sex"
            ],
            "dietary_recommendations": [
                "fruits and vegetables (2.5+ cups/day)",
                "whole grains",
                "limit processed meats",
                "limit red meat",
                "adequate fiber intake",
                "limit added sugars"
            ],
            "screening_recommendations": {
                "breast_cancer": "Mammogram every 1-2 years (40+)",
                "cervical_cancer": "Pap test every 3-5 years (21-65)",
                "colorectal_cancer": "Colonoscopy every 10 years (45+)",
                "prostate_cancer": "PSA test discussion with doctor (50+)"
            },
            "vaccination": [
                "HPV vaccine (9-26 years)",
                "Hepatitis B vaccine",
                "COVID-19 vaccine"
            ],
            "sources": ["American Cancer Society", "CDC", "WHO", "National Cancer Institute"]
        }
    }
}

# Medical knowledge metadata
MEDICAL_KNOWLEDGE_METADATA = {
    "version": "1.0.0",
    "last_updated": "2024-01-01",
    "total_diseases": len(GLOBAL_MEDICAL_KNOWLEDGE["diseases"]),
    "total_drugs": len(GLOBAL_MEDICAL_KNOWLEDGE["drugs"]),
    "total_symptoms": len(GLOBAL_MEDICAL_KNOWLEDGE["symptoms"]),
    "total_prevention": len(GLOBAL_MEDICAL_KNOWLEDGE["prevention"]),
    "sources": [
        "World Health Organization (WHO)",
        "Centers for Disease Control and Prevention (CDC)",
        "Food and Drug Administration (FDA)",
        "American Heart Association",
        "American Diabetes Association",
        "American Lung Association",
        "American Cancer Society",
        "Mayo Clinic",
        "National Institutes of Health (NIH)",
        "US Preventive Services Task Force (USPSTF)"
    ],
    "disclaimer": "This information is for educational purposes only and should not replace professional medical advice. Always consult with a healthcare provider for diagnosis and treatment."
}
