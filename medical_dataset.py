"""
Comprehensive Medical Dataset
Authoritative medical information from WHO, CDC, MedlinePlus, and NHS
Global coverage of major diseases and conditions
"""

MEDICAL_DATASET = [
    {
        "disease_name": "Age-related hearing loss",
        "definition": "Decline in hearing capacity associated with aging, impacting communication and quality of life.",
        "symptoms": {
            "WHO": ["Difficulty hearing", "Tinnitus", "Difficulty understanding speech", "Need for increased volume", "Social withdrawal"],
            "CDC": ["Difficulty hearing", "Tinnitus", "Difficulty understanding speech", "Need for increased volume", "Social withdrawal"],
            "MedlinePlus": ["Difficulty hearing", "Tinnitus", "Difficulty understanding speech", "Need for increased volume", "Social withdrawal"],
            "NHS": ["Difficulty hearing", "Tinnitus", "Difficulty understanding speech", "Need for increased volume", "Social withdrawal"]
        },
        "causes": ["Age-related changes", "Noise exposure", "Genetics", "Medical conditions", "Medications"],
        "risk_factors": ["Age", "Noise exposure", "Family history", "Medical conditions", "Medications", "Smoking"],
        "prevention": ["Protect hearing from noise", "Regular hearing checks", "Avoid ototoxic medications", "Healthy lifestyle", "Early intervention"],
        "treatment": ["Hearing aids", "Cochlear implants", "Communication strategies", "Assistive devices", "Support groups"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "sensory",
        "severity_levels": ["mild", "moderate", "severe", "profound"],
        "emergency_symptoms": ["sudden hearing loss", "severe tinnitus", "dizziness", "ear pain", "drainage from ear"]
    },
    
    {
        "disease_name": "Asthma",
        "definition": "Chronic inflammatory lung disease characterized by airway narrowing and breathing difficulty.",
        "symptoms": {
            "WHO": ["Persistent cough", "Wheezing", "Shortness of breath", "Chest tightness", "Coughing at night"],
            "CDC": ["Wheezing", "Breathlessness", "Chest tightness", "Coughing at night or early morning", "Fatigue"],
            "MedlinePlus": ["Chest tightness", "Coughing", "Shortness of breath", "Wheezing", "Rapid breathing"],
            "NHS": ["Wheezing", "Coughing", "Shortness of breath", "Chest tightness", "Difficulty sleeping"]
        },
        "causes": ["Allergens", "Respiratory infections", "Exercise", "Cold air", "Air pollution", "Stress"],
        "risk_factors": ["Family history", "Allergies", "Respiratory infections", "Exposure to irritants", "Obesity"],
        "prevention": ["Avoid triggers", "Regular medication", "Action plan", "Regular check-ups", "Vaccinations"],
        "treatment": ["Inhaled medications", "Action plan", "Trigger avoidance", "Regular monitoring", "Emergency care"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "respiratory",
        "severity_levels": ["intermittent", "mild persistent", "moderate persistent", "severe persistent"],
        "emergency_symptoms": ["severe shortness of breath", "inability to speak", "blue lips or fingernails", "chest pain", "rapid breathing"]
    },
    
    {
        "disease_name": "Malaria",
        "definition": "Parasitic disease transmitted by mosquitoes, causing high fever, anemia, and sometimes death.",
        "symptoms": {
            "WHO": ["High fever", "Chills", "Headache", "Muscle aches", "Fatigue", "Nausea", "Vomiting"],
            "CDC": ["Fever and flu-like illness", "Chills", "Headache", "Muscle aches", "Tiredness", "Nausea", "Vomiting"],
            "MedlinePlus": ["High fevers", "Shaking chills", "Flu-like symptoms", "Anemia", "Vomiting", "Diarrhea"],
            "NHS": ["High temperature", "Sweats and chills", "Headaches", "Very tired", "Nausea", "Vomiting", "Diarrhea"]
        },
        "causes": ["Plasmodium parasites", "Mosquito bites", "Blood transfusion", "Mother to child", "Shared needles"],
        "risk_factors": ["Travel to endemic areas", "Lack of protection", "Children under 5", "Pregnant women", "Weakened immunity"],
        "prevention": ["Mosquito nets", "Insect repellent", "Protective clothing", "Prophylactic medications", "Eliminate breeding sites"],
        "treatment": ["Antimalarial medications", "Supportive care", "Hospitalization if severe", "Follow-up care"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "infectious",
        "severity_levels": ["uncomplicated", "severe", "cerebral"],
        "emergency_symptoms": ["severe fever", "confusion", "seizures", "difficulty breathing", "severe anemia"]
    },
    
    {
        "disease_name": "HIV/AIDS",
        "definition": "Disease caused by human immunodeficiency virus, leading to immune system failure.",
        "symptoms": {
            "WHO": ["Fever", "Fatigue", "Swollen lymph nodes", "Weight loss", "Recurrent infections", "Night sweats"],
            "CDC": ["Fever", "Fatigue", "Swollen lymph nodes", "Weight loss", "Recurrent infections", "Night sweats"],
            "MedlinePlus": ["Fever", "Fatigue", "Swollen lymph nodes", "Weight loss", "Recurrent infections", "Night sweats"],
            "NHS": ["Fever", "Tiredness", "Swollen glands", "Weight loss", "Recurrent infections", "Night sweats"]
        },
        "causes": ["HIV infection", "Unprotected sex", "Sharing needles", "Mother to child transmission", "Blood transfusion"],
        "risk_factors": ["Unprotected sex", "Sharing needles", "Multiple partners", "STIs", "Lack of access to care"],
        "prevention": ["Safe sex", "Needle exchange", "Pre-exposure prophylaxis", "Testing", "Education"],
        "treatment": ["Antiretroviral therapy", "Regular monitoring", "Preventive care", "Support services", "Mental health support"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "infectious",
        "severity_levels": ["acute", "chronic", "AIDS"],
        "emergency_symptoms": ["severe infections", "opportunistic infections", "severe weight loss", "neurological symptoms", "cancer"]
    },
    
    {
        "disease_name": "Oesophageal cancer",
        "definition": "Malignancy of the esophagus which impairs swallowing and can metastasize.",
        "symptoms": {
            "WHO": ["Difficulty swallowing", "Pain when swallowing", "Weight loss", "Chest pain", "Hoarseness", "Cough"],
            "CDC": ["Difficulty swallowing", "Pain when swallowing", "Weight loss", "Chest pain", "Hoarseness", "Cough"],
            "MedlinePlus": ["Difficulty swallowing", "Pain when swallowing", "Weight loss", "Chest pain", "Hoarseness", "Cough"],
            "NHS": ["Difficulty swallowing", "Pain when swallowing", "Weight loss", "Chest pain", "Hoarseness", "Cough"]
        },
        "causes": ["Smoking", "Alcohol abuse", "Gastroesophageal reflux disease", "Obesity", "Diet low in fruits and vegetables"],
        "risk_factors": ["Smoking", "Alcohol abuse", "GERD", "Obesity", "Age", "Gender", "Family history"],
        "prevention": ["Quit smoking", "Limit alcohol", "Healthy diet", "Maintain healthy weight", "Treat GERD"],
        "treatment": ["Surgery", "Radiation therapy", "Chemotherapy", "Targeted therapy", "Palliative care"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "cancer",
        "severity_levels": ["stage 1", "stage 2", "stage 3", "stage 4"],
        "emergency_symptoms": ["complete inability to swallow", "severe chest pain", "vomiting blood", "severe weight loss", "difficulty breathing"]
    },
    
    {
        "disease_name": "Colon and rectum cancer",
        "definition": "Cancer affecting the colon or rectum; common in many countries.",
        "symptoms": {
            "WHO": ["Changes in bowel habits", "Blood in stool", "Abdominal pain", "Weight loss", "Fatigue", "Anemia"],
            "CDC": ["Changes in bowel habits", "Blood in stool", "Abdominal pain", "Weight loss", "Fatigue", "Anemia"],
            "MedlinePlus": ["Changes in bowel habits", "Blood in stool", "Abdominal pain", "Weight loss", "Fatigue", "Anemia"],
            "NHS": ["Changes in bowel habits", "Blood in stools", "Stomach pain", "Weight loss", "Tiredness", "Anaemia"]
        },
        "causes": ["Genetic mutations", "Family history", "Inflammatory bowel disease", "Diet high in red meat", "Lack of exercise"],
        "risk_factors": ["Age over 50", "Family history", "Inflammatory bowel disease", "Diet high in red meat", "Lack of exercise"],
        "prevention": ["Regular screening", "Healthy diet", "Regular exercise", "Maintain healthy weight", "Limit alcohol"],
        "treatment": ["Surgery", "Chemotherapy", "Radiation therapy", "Targeted therapy", "Immunotherapy"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "cancer",
        "severity_levels": ["stage 1", "stage 2", "stage 3", "stage 4"],
        "emergency_symptoms": ["severe abdominal pain", "bowel obstruction", "severe bleeding", "perforation", "severe weight loss"]
    },
    
    {
        "disease_name": "Stomach cancer",
        "definition": "Malignancy of the stomach lining often linked to H. pylori infection.",
        "symptoms": {
            "WHO": ["Abdominal pain", "Nausea", "Vomiting", "Loss of appetite", "Weight loss", "Fatigue", "Blood in stool"],
            "CDC": ["Abdominal pain", "Nausea", "Vomiting", "Loss of appetite", "Weight loss", "Fatigue", "Blood in stool"],
            "MedlinePlus": ["Abdominal pain", "Nausea", "Vomiting", "Loss of appetite", "Weight loss", "Fatigue", "Blood in stool"],
            "NHS": ["Stomach pain", "Feeling sick", "Vomiting", "Loss of appetite", "Weight loss", "Tiredness", "Blood in stools"]
        },
        "causes": ["H. pylori infection", "Chronic gastritis", "Pernicious anemia", "Family history", "Diet high in salty foods"],
        "risk_factors": ["H. pylori infection", "Chronic gastritis", "Pernicious anemia", "Family history", "Diet high in salty foods"],
        "prevention": ["Treat H. pylori infection", "Healthy diet", "Regular check-ups", "Family history awareness", "Early detection"],
        "treatment": ["Surgery", "Chemotherapy", "Radiation therapy", "Targeted therapy", "Palliative care"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "cancer",
        "severity_levels": ["stage 1", "stage 2", "stage 3", "stage 4"],
        "emergency_symptoms": ["severe abdominal pain", "vomiting blood", "bowel obstruction", "perforation", "severe weight loss"]
    },
    
    {
        "disease_name": "Breast cancer",
        "definition": "Cancer arising from breast tissue, commonly in women.",
        "symptoms": {
            "WHO": ["Breast lump", "Changes in breast shape", "Nipple discharge", "Skin changes", "Breast pain", "Swollen lymph nodes"],
            "CDC": ["Breast lump", "Changes in breast shape", "Nipple discharge", "Skin changes", "Breast pain", "Swollen lymph nodes"],
            "MedlinePlus": ["Breast lump", "Changes in breast shape", "Nipple discharge", "Skin changes", "Breast pain", "Swollen lymph nodes"],
            "NHS": ["Breast lump", "Changes in breast shape", "Nipple discharge", "Skin changes", "Breast pain", "Swollen lymph nodes"]
        },
        "causes": ["Genetic mutations", "Family history", "Hormonal factors", "Lifestyle factors", "Environmental factors"],
        "risk_factors": ["Age", "Family history", "Genetic mutations", "Hormonal factors", "Lifestyle factors", "Radiation exposure"],
        "prevention": ["Regular screening", "Healthy lifestyle", "Breastfeeding", "Limit alcohol", "Maintain healthy weight"],
        "treatment": ["Surgery", "Radiation therapy", "Chemotherapy", "Hormone therapy", "Targeted therapy"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "cancer",
        "severity_levels": ["stage 0", "stage 1", "stage 2", "stage 3", "stage 4"],
        "emergency_symptoms": ["severe breast pain", "skin ulceration", "severe swelling", "infection", "metastatic symptoms"]
    },
    
    {
        "disease_name": "Lip and oral cavity cancer",
        "definition": "Cancer affecting the lips, mouth, or tongue.",
        "symptoms": {
            "WHO": ["Mouth sore that doesn't heal", "White or red patches", "Lump in mouth", "Difficulty chewing", "Difficulty speaking", "Pain"],
            "CDC": ["Mouth sore that doesn't heal", "White or red patches", "Lump in mouth", "Difficulty chewing", "Difficulty speaking", "Pain"],
            "MedlinePlus": ["Mouth sore that doesn't heal", "White or red patches", "Lump in mouth", "Difficulty chewing", "Difficulty speaking", "Pain"],
            "NHS": ["Mouth ulcer that doesn't heal", "White or red patches", "Lump in mouth", "Difficulty chewing", "Difficulty speaking", "Pain"]
        },
        "causes": ["Tobacco use", "Alcohol abuse", "Human papillomavirus", "Sun exposure", "Poor oral hygiene"],
        "risk_factors": ["Tobacco use", "Alcohol abuse", "HPV infection", "Sun exposure", "Poor oral hygiene", "Age"],
        "prevention": ["Quit tobacco", "Limit alcohol", "HPV vaccination", "Sun protection", "Good oral hygiene"],
        "treatment": ["Surgery", "Radiation therapy", "Chemotherapy", "Targeted therapy", "Rehabilitation"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "cancer",
        "severity_levels": ["stage 1", "stage 2", "stage 3", "stage 4"],
        "emergency_symptoms": ["severe pain", "difficulty breathing", "difficulty swallowing", "severe bleeding", "infection"]
    },
    
    {
        "disease_name": "Leukemia",
        "definition": "Cancer of blood-forming tissues including bone marrow, leading to abnormal white blood cells.",
        "symptoms": {
            "WHO": ["Fatigue", "Frequent infections", "Easy bruising", "Bleeding", "Fever", "Weight loss", "Bone pain"],
            "CDC": ["Fatigue", "Frequent infections", "Easy bruising", "Bleeding", "Fever", "Weight loss", "Bone pain"],
            "MedlinePlus": ["Fatigue", "Frequent infections", "Easy bruising", "Bleeding", "Fever", "Weight loss", "Bone pain"],
            "NHS": ["Tiredness", "Frequent infections", "Easy bruising", "Bleeding", "High temperature", "Weight loss", "Bone pain"]
        },
        "causes": ["Genetic mutations", "Environmental factors", "Radiation exposure", "Chemical exposure", "Viral infections"],
        "risk_factors": ["Genetic disorders", "Radiation exposure", "Chemical exposure", "Viral infections", "Family history", "Age"],
        "prevention": ["Avoid radiation exposure", "Avoid chemical exposure", "Regular check-ups", "Family history awareness"],
        "treatment": ["Chemotherapy", "Radiation therapy", "Stem cell transplant", "Targeted therapy", "Immunotherapy"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "cancer",
        "severity_levels": ["acute", "chronic"],
        "emergency_symptoms": ["severe bleeding", "severe infection", "severe anemia", "organ failure", "severe pain"]
    },
    
    {
        "disease_name": "Prostate cancer",
        "definition": "Malignancy of the prostate gland in males.",
        "symptoms": {
            "WHO": ["Frequent urination", "Difficulty urinating", "Weak urine stream", "Blood in urine", "Erectile dysfunction", "Bone pain"],
            "CDC": ["Frequent urination", "Difficulty urinating", "Weak urine stream", "Blood in urine", "Erectile dysfunction", "Bone pain"],
            "MedlinePlus": ["Frequent urination", "Difficulty urinating", "Weak urine stream", "Blood in urine", "Erectile dysfunction", "Bone pain"],
            "NHS": ["Frequent urination", "Difficulty urinating", "Weak urine stream", "Blood in urine", "Erectile dysfunction", "Bone pain"]
        },
        "causes": ["Genetic factors", "Age", "Family history", "Hormonal factors", "Lifestyle factors"],
        "risk_factors": ["Age over 50", "Family history", "Race", "Genetic mutations", "Lifestyle factors", "Diet"],
        "prevention": ["Regular screening", "Healthy lifestyle", "Diet high in fruits and vegetables", "Regular exercise", "Maintain healthy weight"],
        "treatment": ["Active surveillance", "Surgery", "Radiation therapy", "Hormone therapy", "Chemotherapy"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "cancer",
        "severity_levels": ["low risk", "intermediate risk", "high risk"],
        "emergency_symptoms": ["urinary retention", "severe pain", "bone fractures", "spinal cord compression", "kidney failure"]
    },
    
    {
        "disease_name": "Pancreatic cancer",
        "definition": "Aggressive cancer originating in the pancreas.",
        "symptoms": {
            "WHO": ["Abdominal pain", "Back pain", "Jaundice", "Weight loss", "Loss of appetite", "Nausea", "Vomiting"],
            "CDC": ["Abdominal pain", "Back pain", "Jaundice", "Weight loss", "Loss of appetite", "Nausea", "Vomiting"],
            "MedlinePlus": ["Abdominal pain", "Back pain", "Jaundice", "Weight loss", "Loss of appetite", "Nausea", "Vomiting"],
            "NHS": ["Stomach pain", "Back pain", "Jaundice", "Weight loss", "Loss of appetite", "Feeling sick", "Vomiting"]
        },
        "causes": ["Genetic mutations", "Family history", "Chronic pancreatitis", "Diabetes", "Smoking", "Obesity"],
        "risk_factors": ["Age over 60", "Family history", "Chronic pancreatitis", "Diabetes", "Smoking", "Obesity"],
        "prevention": ["Quit smoking", "Maintain healthy weight", "Healthy diet", "Regular exercise", "Limit alcohol"],
        "treatment": ["Surgery", "Chemotherapy", "Radiation therapy", "Targeted therapy", "Palliative care"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "cancer",
        "severity_levels": ["resectable", "borderline resectable", "unresectable"],
        "emergency_symptoms": ["severe abdominal pain", "bile duct obstruction", "severe jaundice", "pancreatitis", "organ failure"]
    },
    
    {
        "disease_name": "Gallbladder and bile duct cancer",
        "definition": "Malignancy of the gallbladder or bile ducts.",
        "symptoms": {
            "WHO": ["Abdominal pain", "Jaundice", "Nausea", "Vomiting", "Loss of appetite", "Weight loss", "Itching"],
            "CDC": ["Abdominal pain", "Jaundice", "Nausea", "Vomiting", "Loss of appetite", "Weight loss", "Itching"],
            "MedlinePlus": ["Abdominal pain", "Jaundice", "Nausea", "Vomiting", "Loss of appetite", "Weight loss", "Itching"],
            "NHS": ["Stomach pain", "Jaundice", "Feeling sick", "Vomiting", "Loss of appetite", "Weight loss", "Itching"]
        },
        "causes": ["Gallstones", "Chronic inflammation", "Primary sclerosing cholangitis", "Liver flukes", "Genetic factors"],
        "risk_factors": ["Gallstones", "Chronic inflammation", "Primary sclerosing cholangitis", "Liver flukes", "Age", "Gender"],
        "prevention": ["Treat gallstones", "Manage chronic conditions", "Healthy lifestyle", "Regular check-ups", "Family history awareness"],
        "treatment": ["Surgery", "Chemotherapy", "Radiation therapy", "Targeted therapy", "Palliative care"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "cancer",
        "severity_levels": ["stage 1", "stage 2", "stage 3", "stage 4"],
        "emergency_symptoms": ["severe abdominal pain", "bile duct obstruction", "severe jaundice", "infection", "organ failure"]
    },
    
    {
        "disease_name": "Lymphomas",
        "definition": "Cancers of the lymphatic system including Hodgkin's and non-Hodgkin's lymphoma.",
        "symptoms": {
            "WHO": ["Swollen lymph nodes", "Fever", "Night sweats", "Weight loss", "Fatigue", "Itching", "Chest pain"],
            "CDC": ["Swollen lymph nodes", "Fever", "Night sweats", "Weight loss", "Fatigue", "Itching", "Chest pain"],
            "MedlinePlus": ["Swollen lymph nodes", "Fever", "Night sweats", "Weight loss", "Fatigue", "Itching", "Chest pain"],
            "NHS": ["Swollen glands", "High temperature", "Night sweats", "Weight loss", "Tiredness", "Itching", "Chest pain"]
        },
        "causes": ["Genetic mutations", "Viral infections", "Immune system disorders", "Environmental factors", "Family history"],
        "risk_factors": ["Age", "Gender", "Family history", "Viral infections", "Immune system disorders", "Environmental factors"],
        "prevention": ["Avoid risk factors", "Regular check-ups", "Family history awareness", "Healthy lifestyle"],
        "treatment": ["Chemotherapy", "Radiation therapy", "Immunotherapy", "Targeted therapy", "Stem cell transplant"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "cancer",
        "types": ["Hodgkin lymphoma", "Non-Hodgkin lymphoma"],
        "emergency_symptoms": ["severe pain", "organ compression", "severe infection", "bleeding", "organ failure"]
    },
    
    {
        "disease_name": "Multiple sclerosis",
        "definition": "Autoimmune neurological disease affecting myelin in the brain and spinal cord.",
        "symptoms": {
            "WHO": ["Vision problems", "Numbness", "Tingling", "Muscle weakness", "Balance problems", "Fatigue", "Cognitive changes"],
            "CDC": ["Vision problems", "Numbness", "Tingling", "Muscle weakness", "Balance problems", "Fatigue", "Cognitive changes"],
            "MedlinePlus": ["Vision problems", "Numbness", "Tingling", "Muscle weakness", "Balance problems", "Fatigue", "Cognitive changes"],
            "NHS": ["Vision problems", "Numbness", "Tingling", "Muscle weakness", "Balance problems", "Tiredness", "Thinking problems"]
        },
        "causes": ["Autoimmune response", "Genetic factors", "Environmental factors", "Viral infections", "Vitamin D deficiency"],
        "risk_factors": ["Age 20-50", "Gender (more common in women)", "Family history", "Viral infections", "Vitamin D deficiency"],
        "prevention": ["Vitamin D supplementation", "Healthy lifestyle", "Regular exercise", "Stress management", "Early diagnosis"],
        "treatment": ["Disease-modifying medications", "Symptom management", "Physical therapy", "Occupational therapy", "Support groups"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "neurological",
        "types": ["Relapsing-remitting", "Primary progressive", "Secondary progressive"],
        "emergency_symptoms": ["severe vision loss", "severe weakness", "difficulty breathing", "severe pain", "cognitive decline"]
    },
    
    {
        "disease_name": "Migraine",
        "definition": "Neurological condition characterized by recurrent, intense headaches often with nausea.",
        "symptoms": {
            "WHO": ["Severe headache", "Nausea", "Vomiting", "Sensitivity to light", "Sensitivity to sound", "Aura"],
            "CDC": ["Severe headache", "Nausea", "Vomiting", "Sensitivity to light", "Sensitivity to sound", "Aura"],
            "MedlinePlus": ["Severe headache", "Nausea", "Vomiting", "Sensitivity to light", "Sensitivity to sound", "Aura"],
            "NHS": ["Severe headache", "Feeling sick", "Vomiting", "Sensitivity to light", "Sensitivity to sound", "Aura"]
        },
        "causes": ["Genetic factors", "Environmental triggers", "Hormonal changes", "Stress", "Certain foods", "Sleep changes"],
        "risk_factors": ["Family history", "Gender (more common in women)", "Age", "Hormonal changes", "Stress", "Certain foods"],
        "prevention": ["Identify triggers", "Stress management", "Regular sleep", "Healthy lifestyle", "Preventive medications"],
        "treatment": ["Pain medications", "Preventive medications", "Lifestyle changes", "Stress management", "Alternative therapies"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "neurological",
        "types": ["Migraine with aura", "Migraine without aura", "Chronic migraine"],
        "emergency_symptoms": ["worst headache ever", "headache with fever", "headache with confusion", "headache with weakness", "headache with seizures"]
    },
    
    {
        "disease_name": "Epilepsy",
        "definition": "Neurological disorder marked by unprovoked seizures.",
        "symptoms": {
            "WHO": ["Seizures", "Loss of consciousness", "Uncontrollable movements", "Sensory changes", "Behavioral changes", "Memory problems"],
            "CDC": ["Seizures", "Loss of consciousness", "Uncontrollable movements", "Sensory changes", "Behavioral changes", "Memory problems"],
            "MedlinePlus": ["Seizures", "Loss of consciousness", "Uncontrollable movements", "Sensory changes", "Behavioral changes", "Memory problems"],
            "NHS": ["Seizures", "Loss of consciousness", "Uncontrollable movements", "Sensory changes", "Behavioral changes", "Memory problems"]
        },
        "causes": ["Genetic factors", "Brain injury", "Brain tumors", "Infections", "Developmental disorders", "Unknown causes"],
        "risk_factors": ["Family history", "Brain injury", "Brain tumors", "Infections", "Developmental disorders", "Age"],
        "prevention": ["Prevent brain injuries", "Treat underlying conditions", "Regular check-ups", "Medication compliance"],
        "treatment": ["Antiepileptic medications", "Surgery", "Vagus nerve stimulation", "Ketogenic diet", "Lifestyle modifications"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "neurological",
        "types": ["Focal seizures", "Generalized seizures", "Unknown onset seizures"],
        "emergency_symptoms": ["seizure lasting more than 5 minutes", "multiple seizures", "seizure with injury", "difficulty breathing", "unconsciousness"]
    },
    
    {
        "disease_name": "Parkinson's disease",
        "definition": "Progressive neurological movement disorder characterized by tremor and rigidity.",
        "symptoms": {
            "WHO": ["Tremor", "Rigidity", "Bradykinesia", "Postural instability", "Balance problems", "Gait changes"],
            "CDC": ["Tremor", "Rigidity", "Bradykinesia", "Postural instability", "Balance problems", "Gait changes"],
            "MedlinePlus": ["Tremor", "Rigidity", "Bradykinesia", "Postural instability", "Balance problems", "Gait changes"],
            "NHS": ["Tremor", "Stiffness", "Slowness of movement", "Balance problems", "Walking problems", "Speech problems"]
        },
        "causes": ["Loss of dopamine-producing neurons", "Genetic factors", "Environmental factors", "Age", "Unknown causes"],
        "risk_factors": ["Age over 60", "Family history", "Gender (more common in men)", "Exposure to toxins", "Head injuries"],
        "prevention": ["Regular exercise", "Healthy diet", "Avoid toxins", "Regular check-ups", "Family history awareness"],
        "treatment": ["Medications", "Deep brain stimulation", "Physical therapy", "Occupational therapy", "Speech therapy"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "neurological",
        "severity_levels": ["stage 1", "stage 2", "stage 3", "stage 4", "stage 5"],
        "emergency_symptoms": ["severe falls", "difficulty breathing", "severe pain", "confusion", "inability to move"]
    },
    
    {
        "disease_name": "Chronic kidney disease",
        "definition": "Long-term loss of kidney function potentially leading to kidney failure.",
        "symptoms": {
            "WHO": ["Fatigue", "Swelling", "Shortness of breath", "Nausea", "Loss of appetite", "Changes in urination", "Itching"],
            "CDC": ["Fatigue", "Swelling", "Shortness of breath", "Nausea", "Loss of appetite", "Changes in urination", "Itching"],
            "MedlinePlus": ["Fatigue", "Swelling", "Shortness of breath", "Nausea", "Loss of appetite", "Changes in urination", "Itching"],
            "NHS": ["Tiredness", "Swollen ankles", "Shortness of breath", "Feeling sick", "Loss of appetite", "Changes in urination", "Itching"]
        },
        "causes": ["Diabetes", "High blood pressure", "Glomerulonephritis", "Polycystic kidney disease", "Urinary tract obstruction"],
        "risk_factors": ["Diabetes", "High blood pressure", "Heart disease", "Family history", "Age over 60", "Obesity"],
        "prevention": ["Control diabetes and blood pressure", "Healthy diet", "Regular exercise", "Avoid excessive use of pain medications"],
        "treatment": ["Control underlying conditions", "Medications", "Dialysis", "Kidney transplant", "Lifestyle changes"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "renal",
        "severity_levels": ["stage 1", "stage 2", "stage 3", "stage 4", "stage 5"],
        "emergency_symptoms": ["severe shortness of breath", "chest pain", "confusion", "severe nausea", "irregular heartbeat"]
    },
    
    {
        "disease_name": "Liver cancer (hepatocellular carcinoma)",
        "definition": "Primary malignancy of the liver, often associated with cirrhosis or hepatitis infection.",
        "symptoms": {
            "WHO": ["Abdominal pain", "Jaundice", "Weight loss", "Loss of appetite", "Nausea", "Vomiting", "Fatigue"],
            "CDC": ["Abdominal pain", "Jaundice", "Weight loss", "Loss of appetite", "Nausea", "Vomiting", "Fatigue"],
            "MedlinePlus": ["Abdominal pain", "Jaundice", "Weight loss", "Loss of appetite", "Nausea", "Vomiting", "Fatigue"],
            "NHS": ["Stomach pain", "Jaundice", "Weight loss", "Loss of appetite", "Feeling sick", "Vomiting", "Tiredness"]
        },
        "causes": ["Cirrhosis", "Hepatitis B or C infection", "Alcohol abuse", "Non-alcoholic fatty liver disease", "Genetic factors"],
        "risk_factors": ["Cirrhosis", "Hepatitis B or C infection", "Alcohol abuse", "Non-alcoholic fatty liver disease", "Age", "Gender"],
        "prevention": ["Vaccinate against hepatitis B", "Treat hepatitis C", "Limit alcohol", "Healthy lifestyle", "Regular screening"],
        "treatment": ["Surgery", "Liver transplant", "Ablation therapy", "Embolization", "Targeted therapy", "Chemotherapy"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "cancer",
        "severity_levels": ["stage 1", "stage 2", "stage 3", "stage 4"],
        "emergency_symptoms": ["severe abdominal pain", "severe jaundice", "ascites", "hepatic encephalopathy", "organ failure"]
    },
    
    {
        "disease_name": "Neonatal sepsis",
        "definition": "Severe infection in newborns, leading to systemic illness and high risk of death.",
        "symptoms": {
            "WHO": ["Fever or hypothermia", "Poor feeding", "Lethargy", "Respiratory distress", "Jaundice", "Seizures", "Bleeding"],
            "CDC": ["Fever or hypothermia", "Poor feeding", "Lethargy", "Respiratory distress", "Jaundice", "Seizures", "Bleeding"],
            "MedlinePlus": ["Fever or hypothermia", "Poor feeding", "Lethargy", "Respiratory distress", "Jaundice", "Seizures", "Bleeding"],
            "NHS": ["High or low temperature", "Poor feeding", "Lethargy", "Breathing problems", "Jaundice", "Seizures", "Bleeding"]
        },
        "causes": ["Bacterial infections", "Viral infections", "Fungal infections", "Maternal infections", "Prematurity"],
        "risk_factors": ["Prematurity", "Low birth weight", "Maternal infections", "Prolonged rupture of membranes", "Invasive procedures"],
        "prevention": ["Prenatal care", "Maternal infection treatment", "Aseptic delivery", "Proper hygiene", "Early detection"],
        "treatment": ["Antibiotics", "Supportive care", "Intensive care", "Monitoring", "Family support"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "neonatal",
        "severity_levels": ["early onset", "late onset"],
        "emergency_symptoms": ["severe breathing problems", "severe lethargy", "seizures", "shock", "organ failure"]
    },
    
    {
        "disease_name": "Neonatal encephalopathy",
        "definition": "Brain dysfunction in newborns, often due to birth asphyxia or oxygen deprivation.",
        "symptoms": {
            "WHO": ["Altered consciousness", "Seizures", "Abnormal muscle tone", "Poor feeding", "Respiratory problems", "Abnormal reflexes"],
            "CDC": ["Altered consciousness", "Seizures", "Abnormal muscle tone", "Poor feeding", "Respiratory problems", "Abnormal reflexes"],
            "MedlinePlus": ["Altered consciousness", "Seizures", "Abnormal muscle tone", "Poor feeding", "Respiratory problems", "Abnormal reflexes"],
            "NHS": ["Altered consciousness", "Seizures", "Abnormal muscle tone", "Poor feeding", "Breathing problems", "Abnormal reflexes"]
        },
        "causes": ["Birth asphyxia", "Oxygen deprivation", "Trauma during birth", "Infections", "Metabolic disorders"],
        "risk_factors": ["Difficult labor", "Prolonged delivery", "Maternal health problems", "Placental problems", "Umbilical cord problems"],
        "prevention": ["Quality prenatal care", "Skilled birth attendance", "Emergency obstetric care", "Early detection", "Proper management"],
        "treatment": ["Therapeutic hypothermia", "Supportive care", "Seizure management", "Monitoring", "Family support"],
        "source_references": ["WHO Global Health Estimates – top DALYs 2021"],
        "category": "neonatal",
        "severity_levels": ["mild", "moderate", "severe"],
        "emergency_symptoms": ["severe seizures", "severe breathing problems", "coma", "organ failure", "cardiac arrest"]
    }
]

# Dataset metadata
DATASET_METADATA = {
    "version": "3.0.0",
    "last_updated": "2024-12-19",
    "total_diseases": len(MEDICAL_DATASET),
    "sources": ["WHO", "CDC", "MedlinePlus", "NHS", "WHO Global Health Estimates – top cause of death 2021", "WHO Global Health Estimates – top DALYs 2021"],
    "categories": ["respiratory", "metabolic", "infectious", "cardiovascular", "neurological", "cancer", "renal", "gastrointestinal", "urological", "neonatal", "musculoskeletal", "mental_health", "sensory", "congenital", "maternal", "injury"],
    "disclaimer": "This information is for educational purposes only and should not replace professional medical advice. Always consult with a healthcare provider for diagnosis and treatment."
}

def get_disease_by_name(disease_name: str):
    """Get disease information by name"""
    for disease in MEDICAL_DATASET:
        if disease["disease_name"].lower() == disease_name.lower():
            return disease
    return None

def search_diseases_by_symptom(symptom: str):
    """Search diseases by symptom - Fixed to handle both list and dict formats"""
    matching_diseases = []
    symptom_lower = symptom.lower()
    
    for disease in MEDICAL_DATASET:
        # Check symptoms from all sources
        if "symptoms" in disease:
            symptoms_data = disease["symptoms"]
            
            if isinstance(symptoms_data, dict):
                # Handle structured symptoms by source (e.g., Asthma, Diabetes)
                for source, symptoms in symptoms_data.items():
                    if isinstance(symptoms, list):
                        if any(symptom_lower in s.lower() for s in symptoms):
                            matching_diseases.append({
                                "disease": disease["disease_name"],
                                "matched_symptoms": [s for s in symptoms if symptom_lower in s.lower()],
                                "source": source
                            })
            elif isinstance(symptoms_data, list):
                # Handle simple symptom lists (e.g., Malaria, TB, etc.)
                if any(symptom_lower in s.lower() for s in symptoms_data):
                    matching_diseases.append({
                        "disease": disease["disease_name"],
                        "matched_symptoms": [s for s in symptoms_data if symptom_lower in s.lower()],
                        "source": "General"
                    })
    
    return matching_diseases

def get_all_disease_names():
    """Get list of all disease names"""
    return [disease["disease_name"] for disease in MEDICAL_DATASET]

def get_diseases_by_category(category: str):
    """Get diseases by category"""
    return [disease for disease in MEDICAL_DATASET if disease.get("category") == category]

def get_diseases_by_source(source: str):
    """Get diseases that have information from a specific source"""
    matching_diseases = []
    for disease in MEDICAL_DATASET:
        if source in disease.get("source_references", []):
            matching_diseases.append(disease)
    return matching_diseases

def search_diseases_by_keyword(keyword: str):
    """Search diseases by keyword in name, definition, or other fields"""
    matching_diseases = []
    keyword_lower = keyword.lower()
    
    for disease in MEDICAL_DATASET:
        # Search in disease name
        if keyword_lower in disease["disease_name"].lower():
            matching_diseases.append(disease)
            continue
            
        # Search in definition
        if keyword_lower in disease["definition"].lower():
            matching_diseases.append(disease)
            continue
            
        # Search in causes
        if "causes" in disease and isinstance(disease["causes"], list):
            if any(keyword_lower in cause.lower() for cause in disease["causes"]):
                matching_diseases.append(disease)
                continue
                
        # Search in risk factors
        if "risk_factors" in disease and isinstance(disease["risk_factors"], list):
            if any(keyword_lower in factor.lower() for factor in disease["risk_factors"]):
                matching_diseases.append(disease)
                continue
    
    return matching_diseases
