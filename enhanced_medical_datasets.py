import json
import requests
import pandas as pd
from typing import Dict, List, Any
import os

class EnhancedMedicalDatasetLoader:
    """Load and integrate multiple medical datasets for comprehensive knowledge base"""
    
    def __init__(self):
        self.datasets = {}
        self.combined_knowledge = {}
        
    def load_disease_database(self):
        """Load comprehensive disease database with symptoms, causes, treatments"""
        diseases = {
            "diabetes": {
                "description": "Diabetes is a chronic disease affecting how your body turns food into energy.",
                "types": ["Type 1 Diabetes", "Type 2 Diabetes", "Gestational Diabetes", "Prediabetes"],
                "symptoms": [
                    "Increased thirst", "Frequent urination", "Extreme hunger", "Unexplained weight loss",
                    "Fatigue", "Blurred vision", "Slow-healing sores", "Frequent infections"
                ],
                "causes": [
                    "Genetic factors", "Lifestyle factors", "Autoimmune response", "Insulin resistance"
                ],
                "risk_factors": [
                    "Family history", "Obesity", "Physical inactivity", "Age over 45",
                    "High blood pressure", "High cholesterol", "Polycystic ovary syndrome"
                ],
                "complications": [
                    "Heart disease", "Kidney damage", "Eye damage", "Nerve damage",
                    "Foot problems", "Skin conditions", "Hearing impairment"
                ],
                "treatment": [
                    "Blood sugar monitoring", "Insulin therapy", "Oral medications",
                    "Diet and exercise", "Weight management", "Regular checkups"
                ],
                "prevention": [
                    "Healthy eating", "Regular exercise", "Weight management",
                    "Regular blood sugar testing", "Avoid smoking"
                ]
            },
            "cancer": {
                "description": "Cancer is a group of diseases involving abnormal cell growth with potential to invade other parts of the body.",
                "types": [
                    "Breast Cancer", "Lung Cancer", "Prostate Cancer", "Colorectal Cancer",
                    "Skin Cancer", "Leukemia", "Lymphoma", "Brain Cancer"
                ],
                "symptoms": [
                    "Unexplained weight loss", "Fatigue", "Pain", "Skin changes",
                    "Changes in bowel habits", "Persistent cough", "Unusual bleeding"
                ],
                "causes": [
                    "Genetic mutations", "Environmental factors", "Lifestyle choices",
                    "Viral infections", "Radiation exposure", "Chemical exposure"
                ],
                "risk_factors": [
                    "Age", "Family history", "Tobacco use", "Alcohol consumption",
                    "Obesity", "Exposure to radiation", "Certain infections"
                ],
                "treatment": [
                    "Surgery", "Chemotherapy", "Radiation therapy", "Immunotherapy",
                    "Targeted therapy", "Hormone therapy", "Stem cell transplant"
                ],
                "prevention": [
                    "Avoid tobacco", "Limit alcohol", "Maintain healthy weight",
                    "Regular exercise", "Healthy diet", "Sun protection", "Regular screenings"
                ]
            },
            "hypertension": {
                "description": "Hypertension (high blood pressure) is a common condition affecting blood vessels.",
                "types": ["Primary Hypertension", "Secondary Hypertension"],
                "symptoms": [
                    "Headaches", "Shortness of breath", "Nosebleeds", "Chest pain",
                    "Dizziness", "Vision problems", "Irregular heartbeat"
                ],
                "causes": [
                    "Genetic factors", "Lifestyle choices", "Underlying conditions",
                    "Medications", "Age-related changes"
                ],
                "risk_factors": [
                    "Age", "Family history", "Obesity", "Physical inactivity",
                    "Tobacco use", "High salt diet", "Stress", "Chronic conditions"
                ],
                "complications": [
                    "Heart disease", "Stroke", "Kidney disease", "Eye damage",
                    "Cognitive decline", "Sexual dysfunction"
                ],
                "treatment": [
                    "Lifestyle changes", "Blood pressure medications", "Regular monitoring",
                    "Stress management", "Diet modifications"
                ],
                "prevention": [
                    "Healthy diet", "Regular exercise", "Weight management",
                    "Limit alcohol", "Quit smoking", "Stress reduction"
                ]
            }
        }
        
        self.datasets['diseases'] = diseases
        print(f"✅ Loaded {len(diseases)} comprehensive diseases")
        return diseases
    
    def load_pediatric_care_database(self):
        """Load comprehensive pediatric care information"""
        pediatric_care = {
            "newborn_care": {
                "description": "Essential care for newborns (0-3 months)",
                "feeding": [
                    "Breastfeeding every 2-3 hours", "Formula feeding guidelines",
                    "Signs of adequate nutrition", "Burping techniques",
                    "Growth monitoring"
                ],
                "sleep": [
                    "16-17 hours daily", "Safe sleep practices", "Back to sleep",
                    "Room sharing", "Avoid soft bedding"
                ],
                "development": [
                    "Lifting head", "Following objects", "Responding to sounds",
                    "Social smiling", "Grasping objects"
                ],
                "health_monitoring": [
                    "Regular checkups", "Vaccination schedule", "Growth charts",
                    "Developmental milestones", "Jaundice monitoring"
                ],
                "safety": [
                    "Car seat safety", "Safe handling", "Temperature monitoring",
                    "Infection prevention", "Emergency preparedness"
                ]
            },
            "infant_care": {
                "description": "Care for infants (3-12 months)",
                "feeding": [
                    "Introduction to solid foods", "Breastfeeding/formula continuation",
                    "Food allergy awareness", "Self-feeding development",
                    "Proper nutrition balance"
                ],
                "development": [
                    "Rolling over", "Sitting up", "Crawling", "First words",
                    "Object permanence", "Social interaction"
                ],
                "sleep": [
                    "12-15 hours daily", "Sleep training options", "Night wakings",
                    "Napping schedule", "Bedtime routine"
                ],
                "safety": [
                    "Baby-proofing home", "Choking prevention", "Fall protection",
                    "Poison control", "Supervision guidelines"
                ],
                "health": [
                    "Well-baby visits", "Vaccinations", "Teething care",
                    "Common illness management", "Growth monitoring"
                ]
            },
            "toddler_care": {
                "description": "Care for toddlers (1-3 years)",
                "development": [
                    "Walking and running", "Language development", "Potty training",
                    "Social skills", "Independence building"
                ],
                "nutrition": [
                    "Balanced meals", "Picky eating management", "Healthy snacks",
                    "Hydration", "Portion control"
                ],
                "behavior": [
                    "Tantrum management", "Positive discipline", "Boundary setting",
                    "Emotional regulation", "Social interaction"
                ],
                "safety": [
                    "Childproofing", "Car safety", "Water safety", "Stranger danger",
                    "Emergency procedures"
                ],
                "health": [
                    "Regular checkups", "Dental care", "Vision screening",
                    "Hearing tests", "Developmental assessment"
                ]
            },
            "childhood_illnesses": {
                "description": "Common childhood illnesses and their management",
                "fever": {
                    "causes": ["Viral infections", "Bacterial infections", "Teething"],
                    "management": ["Acetaminophen", "Ibuprofen", "Cool compresses", "Hydration"],
                    "when_to_seek_help": "High fever, persistent fever, or concerning symptoms"
                },
                "ear_infections": {
                    "symptoms": ["Ear pain", "Fever", "Irritability", "Difficulty sleeping"],
                    "treatment": ["Pain relief", "Antibiotics if bacterial", "Follow-up care"],
                    "prevention": ["Good hygiene", "Avoiding secondhand smoke", "Vaccinations"]
                },
                "respiratory_infections": {
                    "types": ["Common cold", "Bronchitis", "Pneumonia", "Croup"],
                    "symptoms": ["Cough", "Runny nose", "Fever", "Difficulty breathing"],
                    "treatment": ["Rest", "Hydration", "Humidifier", "Medical care if severe"]
                },
                "gastrointestinal": {
                    "conditions": ["Diarrhea", "Vomiting", "Constipation", "Food poisoning"],
                    "management": ["Hydration", "Bland diet", "Rest", "Medical attention if severe"]
                }
            },
            "vaccination_schedule": {
                "description": "Recommended childhood vaccination schedule",
                "birth": ["Hepatitis B"],
                "2_months": ["DTaP", "Hib", "IPV", "PCV13", "Rotavirus"],
                "4_months": ["DTaP", "Hib", "IPV", "PCV13", "Rotavirus"],
                "6_months": ["DTaP", "Hib", "IPV", "PCV13", "Rotavirus", "Influenza"],
                "12_months": ["MMR", "Varicella", "Hepatitis A", "PCV13"],
                "15_months": ["DTaP", "Hib"],
                "18_months": ["Hepatitis A", "DTaP", "IPV"],
                "4_years": ["DTaP", "IPV", "MMR", "Varicella"]
            }
        }
        
        self.datasets['pediatric_care'] = pediatric_care
        print(f"✅ Loaded {len(pediatric_care)} pediatric care categories")
        return pediatric_care
    
    def load_geriatric_care_database(self):
        """Load comprehensive geriatric care information"""
        geriatric_care = {
            "aging_changes": {
                "description": "Normal physiological changes associated with aging",
                "cardiovascular": [
                    "Decreased heart function", "Stiffer blood vessels",
                    "Reduced cardiac output", "Increased blood pressure",
                    "Higher risk of heart disease"
                ],
                "respiratory": [
                    "Decreased lung capacity", "Weaker respiratory muscles",
                    "Reduced oxygen exchange", "Increased breathing effort",
                    "Higher risk of respiratory infections"
                ],
                "musculoskeletal": [
                    "Decreased muscle mass", "Reduced bone density",
                    "Joint stiffness", "Balance problems", "Slower healing"
                ],
                "cognitive": [
                    "Slower processing speed", "Memory changes",
                    "Reduced attention span", "Slower reaction time",
                    "Maintained wisdom and experience"
                ],
                "sensory": [
                    "Vision changes", "Hearing loss", "Reduced taste/smell",
                    "Decreased touch sensitivity", "Balance issues"
                ]
            },
            "common_geriatric_conditions": {
                "description": "Health conditions commonly affecting older adults",
                "arthritis": {
                    "types": ["Osteoarthritis", "Rheumatoid arthritis", "Gout"],
                    "symptoms": ["Joint pain", "Stiffness", "Swelling", "Reduced mobility"],
                    "management": ["Medications", "Physical therapy", "Exercise", "Joint protection"]
                },
                "osteoporosis": {
                    "description": "Bone density loss increasing fracture risk",
                    "risk_factors": ["Age", "Gender", "Family history", "Low calcium intake"],
                    "prevention": ["Calcium supplements", "Vitamin D", "Weight-bearing exercise"],
                    "treatment": ["Bisphosphonates", "Hormone therapy", "Fall prevention"]
                },
                "dementia": {
                    "types": ["Alzheimer's disease", "Vascular dementia", "Lewy body dementia"],
                    "symptoms": ["Memory loss", "Confusion", "Behavioral changes", "Personality changes"],
                    "management": ["Medications", "Behavioral therapy", "Safety measures", "Caregiver support"]
                },
                "depression": {
                    "risk_factors": ["Social isolation", "Chronic illness", "Loss of independence"],
                    "symptoms": ["Persistent sadness", "Loss of interest", "Sleep changes", "Appetite changes"],
                    "treatment": ["Antidepressants", "Therapy", "Social engagement", "Exercise"]
                }
            },
            "medication_management": {
                "description": "Special considerations for medication use in older adults",
                "polypharmacy": {
                    "risks": ["Drug interactions", "Side effects", "Non-adherence", "Cost burden"],
                    "management": ["Regular medication review", "Deprescribing when appropriate", "Simplified regimens"]
                },
                "side_effects": [
                    "Increased sensitivity", "Dizziness", "Confusion", "Falls risk",
                    "Gastrointestinal issues", "Kidney/liver concerns"
                ],
                "monitoring": [
                    "Regular blood tests", "Kidney function", "Liver function",
                    "Medication levels", "Side effect assessment"
                ],
                "safety_tips": [
                    "Use pill organizers", "Keep medication list", "Regular doctor visits",
                    "Report side effects", "Avoid alcohol interactions"
                ]
            },
            "fall_prevention": {
                "description": "Strategies to prevent falls in older adults",
                "risk_factors": [
                    "Balance problems", "Muscle weakness", "Vision problems",
                    "Medication side effects", "Environmental hazards"
                ],
                "home_safety": [
                    "Remove tripping hazards", "Improve lighting", "Install grab bars",
                    "Secure rugs", "Clear pathways"
                ],
                "exercise_programs": [
                    "Balance training", "Strength training", "Flexibility exercises",
                    "Tai chi", "Walking programs"
                ],
                "medical_assessment": [
                    "Vision check", "Medication review", "Balance evaluation",
                    "Foot care", "Bone health assessment"
                ]
            },
            "nutrition_guidelines": {
                "description": "Nutritional needs and recommendations for older adults",
                "caloric_needs": [
                    "Reduced calorie requirements", "Maintain protein intake",
                    "Adequate fiber", "Proper hydration", "Vitamin supplementation"
                ],
                "special_considerations": [
                    "Difficulty chewing", "Reduced appetite", "Digestive changes",
                    "Medication interactions", "Chronic disease management"
                ],
                "recommended_foods": [
                    "Lean proteins", "Whole grains", "Fruits and vegetables",
                    "Low-fat dairy", "Healthy fats"
                ],
                "hydration": [
                    "8-10 glasses daily", "Monitor for dehydration",
                    "Limit caffeine", "Consider fluid restrictions if needed"
                ]
            }
        }
        
        self.datasets['geriatric_care'] = geriatric_care
        print(f"✅ Loaded {len(geriatric_care)} geriatric care categories")
        return geriatric_care
    
    def load_mental_health_database(self):
        """Load comprehensive mental health information"""
        mental_health = {
            "anxiety_disorders": {
                "description": "Mental health conditions characterized by excessive worry and fear",
                "types": [
                    "Generalized Anxiety Disorder (GAD)", "Panic Disorder",
                    "Social Anxiety Disorder", "Specific Phobias",
                    "Separation Anxiety Disorder", "Agoraphobia"
                ],
                "symptoms": [
                    "Excessive worry", "Restlessness", "Fatigue", "Difficulty concentrating",
                    "Irritability", "Muscle tension", "Sleep problems"
                ],
                "causes": [
                    "Genetic factors", "Brain chemistry", "Environmental stress",
                    "Trauma", "Personality traits", "Medical conditions"
                ],
                "treatment": [
                    "Cognitive Behavioral Therapy (CBT)", "Medications (SSRIs, SNRIs)",
                    "Lifestyle changes", "Stress management", "Support groups"
                ],
                "coping_strategies": [
                    "Deep breathing", "Progressive muscle relaxation", "Mindfulness",
                    "Regular exercise", "Healthy sleep habits", "Limit caffeine"
                ]
            },
            "depression": {
                "description": "Mood disorder causing persistent sadness and loss of interest",
                "types": [
                    "Major Depressive Disorder", "Persistent Depressive Disorder",
                    "Seasonal Affective Disorder", "Postpartum Depression",
                    "Bipolar Depression", "Atypical Depression"
                ],
                "symptoms": [
                    "Persistent sadness", "Loss of interest", "Changes in appetite",
                    "Sleep problems", "Fatigue", "Feelings of worthlessness",
                    "Difficulty concentrating", "Thoughts of death"
                ],
                "risk_factors": [
                    "Family history", "Trauma", "Chronic illness", "Substance abuse",
                    "Life changes", "Personality traits"
                ],
                "treatment": [
                    "Psychotherapy", "Antidepressant medications", "Electroconvulsive therapy",
                    "Transcranial magnetic stimulation", "Lifestyle modifications"
                ],
                "self_help": [
                    "Regular exercise", "Healthy diet", "Adequate sleep",
                    "Social connection", "Stress management", "Avoid alcohol"
                ]
            },
            "bipolar_disorder": {
                "description": "Mental health condition with extreme mood swings",
                "types": [
                    "Bipolar I Disorder", "Bipolar II Disorder",
                    "Cyclothymic Disorder", "Other Specified Bipolar Disorder"
                ],
                "manic_symptoms": [
                    "Elevated mood", "Increased energy", "Decreased need for sleep",
                    "Racing thoughts", "Impulsive behavior", "Grandiosity"
                ],
                "depressive_symptoms": [
                    "Depressed mood", "Loss of interest", "Fatigue",
                    "Feelings of worthlessness", "Suicidal thoughts"
                ],
                "treatment": [
                    "Mood stabilizers", "Antipsychotics", "Antidepressants",
                    "Psychotherapy", "Lifestyle management", "Regular monitoring"
                ],
                "management": [
                    "Medication adherence", "Regular therapy", "Sleep schedule",
                    "Stress reduction", "Avoiding triggers", "Support system"
                ]
            },
            "post_traumatic_stress_disorder": {
                "description": "Mental health condition triggered by traumatic events",
                "symptoms": [
                    "Intrusive memories", "Nightmares", "Flashbacks",
                    "Avoidance", "Negative changes in thinking", "Hyperarousal"
                ],
                "causes": [
                    "Combat exposure", "Physical assault", "Sexual assault",
                    "Accidents", "Natural disasters", "Childhood trauma"
                ],
                "treatment": [
                    "Trauma-focused therapy", "Eye Movement Desensitization and Reprocessing (EMDR)",
                    "Medications (SSRIs)", "Group therapy", "Support groups"
                ],
                "coping_strategies": [
                    "Grounding techniques", "Mindfulness", "Regular exercise",
                    "Creative expression", "Social support", "Professional help"
                ]
            },
            "eating_disorders": {
                "description": "Mental health conditions affecting eating behaviors",
                "types": [
                    "Anorexia Nervosa", "Bulimia Nervosa", "Binge Eating Disorder",
                    "Avoidant/Restrictive Food Intake Disorder", "Other Specified Feeding Disorders"
                ],
                "anorexia": {
                    "symptoms": ["Severe food restriction", "Intense fear of weight gain", "Body image distortion"],
                    "complications": ["Malnutrition", "Heart problems", "Bone loss", "Organ damage"]
                },
                "bulimia": {
                    "symptoms": ["Binge eating", "Compensatory behaviors", "Body image concerns"],
                    "complications": ["Electrolyte imbalance", "Dental problems", "Digestive issues"]
                },
                "treatment": [
                    "Medical monitoring", "Nutritional counseling", "Psychotherapy",
                    "Medications", "Family therapy", "Support groups"
                ]
            },
            "substance_use_disorders": {
                "description": "Mental health conditions involving problematic substance use",
                "types": [
                    "Alcohol Use Disorder", "Opioid Use Disorder",
                    "Stimulant Use Disorder", "Cannabis Use Disorder"
                ],
                "signs": [
                    "Increased tolerance", "Withdrawal symptoms", "Loss of control",
                    "Continued use despite problems", "Neglecting responsibilities"
                ],
                "treatment": [
                    "Detoxification", "Medication-assisted treatment", "Behavioral therapy",
                    "Support groups", "Aftercare programs", "Family therapy"
                ],
                "recovery": [
                    "Long-term treatment", "Lifestyle changes", "Support systems",
                    "Relapse prevention", "Ongoing monitoring"
                ]
            },
            "mental_health_first_aid": {
                "description": "Initial support for mental health crises",
                "crisis_recognition": [
                    "Suicidal thoughts", "Self-harm", "Panic attacks",
                    "Psychotic episodes", "Severe anxiety", "Substance overdose"
                ],
                "response_steps": [
                    "Assess risk", "Listen non-judgmentally", "Give reassurance",
                    "Encourage professional help", "Encourage self-help strategies"
                ],
                "emergency_actions": [
                    "Call crisis hotlines", "Contact mental health professionals",
                    "Emergency services if immediate danger", "Stay with person if safe"
                ],
                "prevention": [
                    "Mental health education", "Early intervention", "Reducing stigma",
                    "Building resilience", "Social support networks"
                ]
            }
        }
        
        self.datasets['mental_health'] = mental_health
        print(f"✅ Loaded {len(mental_health)} mental health categories")
        return mental_health
    
    def load_symptom_database(self):
        """Load comprehensive symptom database with associated conditions"""
        symptoms = {
            "chest_pain": {
                "description": "Pain or discomfort in the chest area",
                "possible_causes": [
                    "Heart attack", "Angina", "Heartburn", "Pneumonia",
                    "Pulmonary embolism", "Costochondritis", "Anxiety"
                ],
                "emergency_signs": [
                    "Severe crushing pain", "Pain radiating to arm/jaw",
                    "Shortness of breath", "Nausea", "Sweating"
                ],
                "when_to_seek_help": "Immediate medical attention if severe or accompanied by other symptoms",
                "diagnostic_tests": [
                    "ECG", "Blood tests", "Chest X-ray", "CT scan",
                    "Stress test", "Coronary angiography"
                ]
            },
            "headache": {
                "description": "Pain in the head or upper neck",
                "types": [
                    "Tension headache", "Migraine", "Cluster headache",
                    "Sinus headache", "Rebound headache"
                ],
                "triggers": [
                    "Stress", "Dehydration", "Poor sleep", "Eye strain",
                    "Certain foods", "Hormonal changes", "Weather changes"
                ],
                "treatment": [
                    "Pain relievers", "Rest", "Hydration", "Stress management",
                    "Regular sleep", "Eye care", "Avoiding triggers"
                ],
                "when_to_seek_help": "Severe, sudden, or accompanied by neurological symptoms"
            },
            "fever": {
                "description": "Elevated body temperature above normal range",
                "normal_range": "97°F (36.1°C) to 99°F (37.2°C)",
                "fever_levels": {
                    "low_grade": "99.1°F to 100.4°F (37.3°C to 38.0°C)",
                    "moderate": "100.4°F to 103.1°F (38.1°C to 39.5°C)",
                    "high": "103.1°F to 105.8°F (39.6°C to 41.0°C)",
                    "very_high": "Above 105.8°F (41.0°C)"
                },
                "common_causes": [
                    "Viral infections", "Bacterial infections", "Inflammatory conditions",
                    "Heat exhaustion", "Medications", "Autoimmune diseases"
                ],
                "treatment": [
                    "Rest", "Hydration", "Fever reducers", "Cool compresses",
                    "Light clothing", "Monitor temperature"
                ],
                "when_to_seek_help": "High fever, persistent fever, or accompanied by severe symptoms"
            }
        }
        
        self.datasets['symptoms'] = symptoms
        print(f"✅ Loaded {len(symptoms)} symptom categories")
        return symptoms
    
    def load_medication_database(self):
        """Load medication information database"""
        medications = {
            "aspirin": {
                "generic_name": "Acetylsalicylic acid",
                "drug_class": "Nonsteroidal anti-inflammatory drug (NSAID)",
                "uses": [
                    "Pain relief", "Fever reduction", "Blood thinning",
                    "Heart attack prevention", "Stroke prevention"
                ],
                "side_effects": [
                    "Stomach upset", "Bleeding risk", "Allergic reactions",
                    "Ringing in ears", "Stomach ulcers"
                ],
                "contraindications": [
                    "Bleeding disorders", "Stomach ulcers", "Allergy to aspirin",
                    "Children under 18 with viral infections"
                ],
                "dosage": "Usually 81-325 mg daily for heart protection",
                "interactions": [
                    "Blood thinners", "Other NSAIDs", "Alcohol",
                    "Certain herbs and supplements"
                ]
            },
            "metformin": {
                "generic_name": "Metformin hydrochloride",
                "drug_class": "Biguanide antidiabetic",
                "uses": [
                    "Type 2 diabetes treatment", "Blood sugar control",
                    "Polycystic ovary syndrome", "Weight management"
                ],
                "side_effects": [
                    "Nausea", "Diarrhea", "Stomach upset", "Metallic taste",
                    "Lactic acidosis (rare)"
                ],
                "contraindications": [
                    "Severe kidney disease", "Heart failure", "Metabolic acidosis",
                    "Allergy to metformin"
                ],
                "dosage": "Usually 500-2550 mg daily in divided doses",
                "interactions": [
                    "Alcohol", "Contrast dyes", "Certain heart medications"
                ]
            }
        }
        
        self.datasets['medications'] = medications
        print(f"✅ Loaded {len(medications)} medication categories")
        return medications
    
    def load_emergency_protocols(self):
        """Load emergency medical protocols and first aid information"""
        emergency_protocols = {
            "cardiac_arrest": {
                "description": "Sudden loss of heart function",
                "signs": [
                    "Unconsciousness", "No breathing", "No pulse",
                    "Chest not rising", "No response to stimuli"
                ],
                "immediate_action": [
                    "Call emergency services (911)",
                    "Begin chest compressions",
                    "Use AED if available",
                    "Continue until help arrives"
                ],
                "cpr_steps": [
                    "Check responsiveness",
                    "Call for help",
                    "Open airway",
                    "Give 2 rescue breaths",
                    "Perform 30 chest compressions",
                    "Repeat cycle"
                ],
                "prevention": [
                    "Regular checkups", "Healthy lifestyle", "Manage risk factors",
                    "Learn CPR", "Know emergency numbers"
                ]
            },
            "choking": {
                "description": "Blockage of airway preventing breathing",
                "signs": [
                    "Unable to speak", "Difficulty breathing", "Coughing",
                    "Panic", "Blue lips/fingernails"
                ],
                "treatment": [
                    "Heimlich maneuver for adults",
                    "Back blows and chest thrusts for infants",
                    "Call emergency services if severe"
                ],
                "heimlich_technique": [
                    "Stand behind person",
                    "Wrap arms around waist",
                    "Make fist above navel",
                    "Give quick upward thrusts"
                ],
                "when_to_seek_help": "Immediate if person cannot breathe or speak"
            },
            "severe_bleeding": {
                "description": "Heavy blood loss requiring immediate attention",
                "signs": [
                    "Bright red blood", "Blood soaking through bandages",
                    "Dizziness", "Weakness", "Rapid breathing"
                ],
                "treatment": [
                    "Apply direct pressure",
                    "Elevate injured area",
                    "Use clean cloth or bandage",
                    "Call emergency services"
                ],
                "pressure_technique": [
                    "Use clean cloth or sterile bandage",
                    "Apply firm pressure directly to wound",
                    "Maintain pressure until bleeding stops",
                    "Do not remove soaked bandages"
                ],
                "when_to_seek_help": "Immediate if bleeding is severe or doesn't stop"
            }
        }
        
        self.datasets['emergency_protocols'] = emergency_protocols
        print(f"✅ Loaded {len(emergency_protocols)} emergency protocols")
        return emergency_protocols
    
    def load_preventive_care(self):
        """Load preventive care guidelines and recommendations"""
        preventive_care = {
            "vaccinations": {
                "description": "Immunizations to prevent infectious diseases",
                "childhood_vaccines": [
                    "DTaP (Diphtheria, Tetanus, Pertussis)",
                    "MMR (Measles, Mumps, Rubella)",
                    "Varicella (Chickenpox)",
                    "Hepatitis A & B",
                    "Hib (Haemophilus influenzae type b)",
                    "PCV13 (Pneumococcal)",
                    "Rotavirus", "IPV (Polio)"
                ],
                "adult_vaccines": [
                    "Tdap booster", "Influenza (annual)",
                    "Pneumococcal", "Shingles", "COVID-19"
                ],
                "schedule": "Follow CDC recommended immunization schedule",
                "benefits": [
                    "Prevent serious diseases", "Protect vulnerable populations",
                    "Reduce healthcare costs", "Maintain community immunity"
                ]
            },
            "screening_tests": {
                "description": "Regular tests to detect conditions early",
                "cancer_screening": {
                    "breast_cancer": "Mammogram every 1-2 years starting at age 40-50",
                    "cervical_cancer": "Pap smear every 3-5 years starting at age 21",
                    "colorectal_cancer": "Colonoscopy every 10 years starting at age 45-50",
                    "prostate_cancer": "PSA test discussion with doctor starting at age 50"
                },
                "cardiovascular_screening": [
                    "Blood pressure check (annual)",
                    "Cholesterol test (every 4-6 years)",
                    "Blood glucose test (every 3 years after age 45)"
                ],
                "general_health": [
                    "Physical exam (annual)",
                    "Dental checkup (every 6 months)",
                    "Eye exam (every 2 years)",
                    "Skin cancer screening (annual)"
                ]
            },
            "lifestyle_recommendations": {
                "description": "Healthy lifestyle practices for disease prevention",
                "nutrition": [
                    "Balanced diet with fruits and vegetables",
                    "Limit processed foods and added sugars",
                    "Adequate protein and healthy fats",
                    "Stay hydrated with water"
                ],
                "physical_activity": [
                    "150 minutes moderate exercise weekly",
                    "Strength training 2-3 times weekly",
                    "Flexibility and balance exercises",
                    "Reduce sedentary time"
                ],
                "sleep": [
                    "7-9 hours quality sleep nightly",
                    "Consistent sleep schedule",
                    "Good sleep hygiene practices",
                    "Address sleep disorders"
                ],
                "stress_management": [
                    "Regular relaxation techniques",
                    "Mindfulness and meditation",
                    "Social connections",
                    "Professional help when needed"
                ]
            }
        }
        
        self.datasets['preventive_care'] = preventive_care
        print(f"✅ Loaded {len(preventive_care)} preventive care categories")
        return preventive_care
    
    def load_specialized_medical_datasets(self):
        """Load specialized medical datasets for specific use cases"""
        
        # Add specialized cardiology information
        cardiology = {
            "heart_attack": {
                "description": "Acute myocardial infarction - life-threatening heart condition",
                "warning_signs": [
                    "Chest pain or pressure", "Pain spreading to arms, neck, jaw",
                    "Shortness of breath", "Cold sweat", "Nausea", "Lightheadedness"
                ],
                "immediate_action": [
                    "Call 911 immediately", "Chew aspirin if available",
                    "Stay calm and rest", "Do not drive yourself"
                ],
                "risk_factors": [
                    "Age over 45", "Family history", "Smoking", "High blood pressure",
                    "High cholesterol", "Diabetes", "Obesity", "Physical inactivity"
                ],
                "prevention": [
                    "Regular checkups", "Control blood pressure", "Manage cholesterol",
                    "Quit smoking", "Exercise regularly", "Healthy diet"
                ]
            },
            "stroke": {
                "description": "Brain attack caused by blocked or ruptured blood vessels",
                "warning_signs": [
                    "Face drooping", "Arm weakness", "Speech difficulty",
                    "Sudden severe headache", "Vision problems", "Balance issues"
                ],
                "immediate_action": [
                    "Call 911 immediately", "Note time of onset",
                    "Do not wait for symptoms to improve", "Stay with the person"
                ],
                "risk_factors": [
                    "High blood pressure", "Atrial fibrillation", "Diabetes",
                    "High cholesterol", "Smoking", "Obesity", "Family history"
                ],
                "prevention": [
                    "Control blood pressure", "Manage atrial fibrillation",
                    "Quit smoking", "Exercise regularly", "Healthy diet"
                ]
            }
        }
        
        # Add specialized neurology information
        neurology = {
            "migraine": {
                "description": "Severe recurring headache with neurological symptoms",
                "symptoms": [
                    "Intense throbbing pain", "Nausea and vomiting", "Light sensitivity",
                    "Sound sensitivity", "Aura (visual disturbances)", "Dizziness"
                ],
                "triggers": [
                    "Stress", "Hormonal changes", "Certain foods", "Sleep changes",
                    "Weather changes", "Bright lights", "Strong smells"
                ],
                "treatment": [
                    "Pain medications", "Triptans", "Preventive medications",
                    "Lifestyle modifications", "Stress management", "Regular sleep"
                ],
                "prevention": [
                    "Identify triggers", "Maintain regular sleep", "Exercise regularly",
                    "Stress management", "Avoid trigger foods", "Regular meals"
                ]
            },
            "epilepsy": {
                "description": "Neurological disorder causing recurrent seizures",
                "seizure_types": [
                    "Generalized seizures", "Focal seizures", "Absence seizures",
                    "Tonic-clonic seizures", "Myoclonic seizures"
                ],
                "symptoms": [
                    "Uncontrollable movements", "Loss of consciousness",
                    "Staring spells", "Confusion", "Memory loss", "Injury risk"
                ],
                "treatment": [
                    "Antiepileptic medications", "Surgery in some cases",
                    "Vagus nerve stimulation", "Ketogenic diet", "Lifestyle modifications"
                ],
                "safety_measures": [
                    "Seizure action plan", "Medical alert bracelet", "Safe environment",
                    "Avoid driving until controlled", "Regular medication"
                ]
            }
        }
        
        # Add specialized oncology information
        oncology = {
            "breast_cancer": {
                "description": "Cancer that forms in breast cells",
                "risk_factors": [
                    "Age over 50", "Family history", "BRCA gene mutations",
                    "Early menstruation", "Late menopause", "Hormone therapy",
                    "Obesity", "Alcohol consumption"
                ],
                "symptoms": [
                    "Breast lump", "Breast pain", "Nipple discharge",
                    "Skin changes", "Nipple retraction", "Swelling"
                ],
                "screening": [
                    "Monthly self-exams", "Clinical breast exams",
                    "Mammograms starting at age 40-50", "MRI for high-risk women"
                ],
                "treatment": [
                    "Surgery", "Radiation therapy", "Chemotherapy",
                    "Hormone therapy", "Targeted therapy", "Immunotherapy"
                ],
                "prevention": [
                    "Regular screening", "Healthy lifestyle", "Limit alcohol",
                    "Maintain healthy weight", "Exercise regularly"
                ]
            },
            "lung_cancer": {
                "description": "Cancer that begins in the lungs",
                "risk_factors": [
                    "Smoking", "Secondhand smoke", "Radon exposure",
                    "Asbestos exposure", "Air pollution", "Family history"
                ],
                "symptoms": [
                    "Persistent cough", "Chest pain", "Shortness of breath",
                    "Coughing up blood", "Weight loss", "Fatigue"
                ],
                "screening": [
                    "Low-dose CT scan for high-risk individuals",
                    "Annual screening for smokers 55-80", "Early detection crucial"
                ],
                "treatment": [
                    "Surgery", "Radiation therapy", "Chemotherapy",
                    "Targeted therapy", "Immunotherapy", "Palliative care"
                ],
                "prevention": [
                    "Don't smoke", "Avoid secondhand smoke", "Test for radon",
                    "Protect against workplace carcinogens", "Healthy diet"
                ]
            }
        }
        
        self.datasets['cardiology'] = cardiology
        self.datasets['neurology'] = neurology
        self.datasets['oncology'] = oncology
        
        print(f"✅ Loaded specialized datasets: cardiology, neurology, oncology")
        return self.datasets

    def combine_all_datasets(self):
        """Combine all medical datasets into comprehensive knowledge base"""
        print("🔄 Combining all medical datasets...")
        
        # Load all datasets
        self.load_disease_database()
        self.load_pediatric_care_database()
        self.load_geriatric_care_database()
        self.load_mental_health_database()
        self.load_specialized_medical_datasets()  # Add this line
        self.load_symptom_database()
        self.load_medication_database()
        self.load_emergency_protocols()
        self.load_preventive_care()
        
        # Combine into single knowledge base
        self.combined_knowledge = {
            "diseases": self.datasets.get('diseases', {}),
            "pediatric_care": self.datasets.get('pediatric_care', {}),
            "geriatric_care": self.datasets.get('geriatric_care', {}),
            "mental_health": self.datasets.get('mental_health', {}),
            "cardiology": self.datasets.get('cardiology', {}),
            "neurology": self.datasets.get('neurology', {}),
            "oncology": self.datasets.get('oncology', {}),
            "symptoms": self.datasets.get('symptoms', {}),
            "medications": self.datasets.get('medications', {}),
            "emergency_protocols": self.datasets.get('emergency_protocols', {}),
            "preventive_care": self.datasets.get('preventive_care', {})
        }
        
        total_entries = sum(len(category) for category in self.combined_knowledge.values())
        print(f"✅ Combined knowledge base created with {total_entries} total entries")
        
        return self.combined_knowledge
    
    def save_combined_knowledge(self, filename="comprehensive_medical_knowledge.json"):
        """Save combined knowledge base to JSON file"""
        try:
            with open(filename, 'w') as f:
                json.dump(self.combined_knowledge, f, indent=2)
            print(f"✅ Combined knowledge saved to {filename}")
        except Exception as e:
            print(f"❌ Error saving combined knowledge: {e}")
    
    def get_statistics(self):
        """Get statistics about the loaded datasets"""
        stats = {}
        for category, data in self.combined_knowledge.items():
            stats[category] = len(data)
        
        total = sum(stats.values())
        print(f"\n📊 Medical Knowledge Base Statistics:")
        print(f"   Total entries: {total}")
        for category, count in stats.items():
            print(f"   {category.replace('_', ' ').title()}: {count}")
        
        return stats

def main():
    """Main function to load and combine all medical datasets"""
    print("🚀 Starting Enhanced Medical Dataset Loading...")
    
    loader = EnhancedMedicalDatasetLoader()
    
    # Load and combine all datasets
    combined_knowledge = loader.combine_all_datasets()
    
    # Save combined knowledge
    loader.save_combined_knowledge()
    
    # Display statistics
    loader.get_statistics()
    
    print("\n🎉 Enhanced medical datasets loaded successfully!")
    print("💡 Next step: Run comprehensive_medical_ingestion.py to integrate with your chatbot")

if __name__ == "__main__":
    main()
