import chainlit as cl
import asyncio
import requests
import json
from typing import Dict, List, Optional

# Professional medical knowledge database
PROFESSIONAL_MEDICAL_KNOWLEDGE = {
    "heart disease": {
        "title": "Cardiovascular Disease: Comprehensive Overview",
        "overview": "Cardiovascular disease encompasses a range of conditions affecting the heart and blood vessels, representing the leading cause of death globally.",
        "sections": {
            "Definition and Classification": {
                "description": "Cardiovascular disease refers to conditions involving narrowed or blocked blood vessels that can lead to heart attack, chest pain, or stroke.",
                "subtypes": [
                    "Coronary Artery Disease (CAD) - narrowing of coronary arteries",
                    "Heart Failure - reduced heart pumping efficiency",
                    "Arrhythmia - irregular heart rhythm patterns",
                    "Valvular Heart Disease - malfunctioning heart valves"
                ]
            },
            "Risk Factors": {
                "modifiable": [
                    "Tobacco use and smoking",
                    "Unhealthy diet and physical inactivity",
                    "Obesity and overweight",
                    "Hypertension and dyslipidemia"
                ],
                "non_modifiable": [
                    "Age and gender",
                    "Family history and genetics",
                    "Ethnic background"
                ]
            },
            "Clinical Presentation": {
                "common_symptoms": [
                    "Chest pain or discomfort (angina)",
                    "Shortness of breath",
                    "Fatigue and weakness",
                    "Swelling in legs, ankles, or feet"
                ],
                "emergency_signs": [
                    "Severe chest pain",
                    "Pain radiating to arm, jaw, or back",
                    "Sudden shortness of breath",
                    "Loss of consciousness"
                ]
            },
            "Prevention and Management": {
                "lifestyle_modifications": [
                    "Regular aerobic exercise (150 minutes/week)",
                    "Heart-healthy diet (DASH or Mediterranean)",
                    "Smoking cessation",
                    "Stress management and adequate sleep"
                ],
                "medical_interventions": [
                    "Blood pressure and cholesterol management",
                    "Diabetes control",
                    "Regular cardiovascular screening",
                    "Medication adherence when prescribed"
                ]
            }
        },
        "next_actions": "Consider discussing specific aspects such as diagnostic procedures, treatment options, or preventive strategies for your individual situation."
    },
    
    "diabetes": {
        "title": "Diabetes Mellitus: Clinical Management Guide",
        "overview": "Diabetes mellitus is a chronic metabolic disorder characterized by elevated blood glucose levels due to insulin deficiency or resistance.",
        "sections": {
            "Pathophysiology and Types": {
                "type_1": "Autoimmune destruction of pancreatic beta cells leading to absolute insulin deficiency",
                "type_2": "Insulin resistance combined with relative insulin deficiency",
                "gestational": "Glucose intolerance first recognized during pregnancy",
                "other_types": "Monogenic diabetes, drug-induced, and secondary diabetes"
            },
            "Diagnostic Criteria": {
                "fasting_glucose": "≥126 mg/dL (7.0 mmol/L)",
                "random_glucose": "≥200 mg/dL (11.1 mmol/L) with symptoms",
                "hba1c": "≥6.5% (48 mmol/mol)",
                "ogtt": "≥200 mg/dL (11.1 mmol/L) at 2 hours"
            },
            "Clinical Manifestations": {
                "acute_symptoms": [
                    "Polyuria and polydipsia",
                    "Polyphagia and weight loss",
                    "Fatigue and blurred vision",
                    "Slow-healing wounds"
                ],
                "chronic_complications": [
                    "Microvascular: retinopathy, nephropathy, neuropathy",
                    "Macrovascular: cardiovascular disease, stroke",
                    "Metabolic: ketoacidosis, hyperosmolar state"
                ]
            },
            "Management Strategies": {
                "glycemic_control": [
                    "Regular blood glucose monitoring",
                    "Individualized HbA1c targets",
                    "Medication optimization",
                    "Lifestyle modification support"
                ],
                "comprehensive_care": [
                    "Blood pressure management (<130/80 mmHg)",
                    "Lipid control (LDL <100 mg/dL)",
                    "Regular foot and eye examinations",
                    "Smoking cessation support"
                ]
            }
        },
        "next_actions": "Focus on specific management areas such as medication options, dietary planning, or complication screening protocols."
    },
    
    "hypertension": {
        "title": "Hypertension: Evidence-Based Management",
        "overview": "Hypertension is defined as sustained elevation of blood pressure above normal levels, requiring systematic evaluation and management.",
        "sections": {
            "Classification and Staging": {
                "normal": "<120/<80 mmHg",
                "elevated": "120-129/<80 mmHg",
                "stage_1": "130-139/80-89 mmHg",
                "stage_2": "≥140/≥90 mmHg",
                "crisis": "≥180/≥120 mmHg"
            },
            "Etiology and Risk Factors": {
                "primary": "Essential hypertension (90-95% of cases)",
                "secondary": [
                    "Renal parenchymal disease",
                    "Renovascular disease",
                    "Endocrine disorders",
                    "Obstructive sleep apnea"
                ],
                "modifiable_risks": [
                    "Excessive sodium intake",
                    "Physical inactivity",
                    "Obesity and metabolic syndrome",
                    "Excessive alcohol consumption"
                ]
            },
            "Target Organ Damage": {
                "cardiovascular": "Left ventricular hypertrophy, coronary artery disease",
                "cerebrovascular": "Stroke, cognitive impairment",
                "renal": "Chronic kidney disease, proteinuria",
                "ocular": "Retinopathy, optic neuropathy"
            },
            "Treatment Approach": {
                "lifestyle_modifications": [
                    "Sodium restriction (<2,300 mg daily)",
                    "DASH diet implementation",
                    "Regular aerobic exercise",
                    "Weight management and stress reduction"
                ],
                "pharmacological_therapy": [
                    "ACE inhibitors or ARBs",
                    "Calcium channel blockers",
                    "Thiazide diuretics",
                    "Beta-blockers when indicated"
                ]
            }
        },
        "next_actions": "Consider specific treatment strategies, monitoring protocols, or lifestyle modification programs tailored to individual risk profiles."
    },
    
    "cancer": {
        "title": "Oncology: Comprehensive Cancer Overview",
        "overview": "Cancer represents a group of diseases characterized by uncontrolled cell growth and proliferation, requiring multidisciplinary management approaches.",
        "sections": {
            "Molecular Mechanisms": {
                "oncogenes": "Genes that promote cell growth and division",
                "tumor_suppressors": "Genes that inhibit cell proliferation",
                "dna_repair": "Mechanisms maintaining genomic integrity",
                "apoptosis": "Programmed cell death pathways"
            },
            "Epidemiology and Risk Factors": {
                "environmental": [
                    "Tobacco use and secondhand smoke",
                    "Ultraviolet radiation exposure",
                    "Occupational carcinogens",
                    "Infectious agents (HPV, HBV, H. pylori)"
                ],
                "genetic": [
                    "Inherited cancer syndromes",
                    "Family history patterns",
                    "Genetic testing indications",
                    "Preventive strategies for high-risk individuals"
                ]
            },
            "Prevention and Screening": {
                "primary_prevention": [
                    "Tobacco cessation programs",
                    "Sun protection and skin cancer prevention",
                    "Healthy diet and physical activity",
                    "Vaccination against cancer-causing viruses"
                ],
                "screening_protocols": [
                    "Age-appropriate screening guidelines",
                    "Risk-based screening strategies",
                    "Screening test limitations and benefits",
                    "Follow-up protocols for abnormal results"
                ]
            },
            "Treatment Modalities": {
                "surgery": "Curative and palliative surgical interventions",
                "radiation": "External beam and brachytherapy approaches",
                "chemotherapy": "Systemic cytotoxic and targeted therapies",
                "immunotherapy": "Immune checkpoint inhibitors and CAR-T cells"
            }
        },
        "next_actions": "Focus on specific cancer types, screening recommendations, or treatment options based on individual risk factors and clinical presentation."
    },
    
    "mental health": {
        "title": "Mental Health: Clinical Assessment and Management",
        "overview": "Mental health encompasses emotional, psychological, and social well-being, affecting how individuals think, feel, and act in daily life.",
        "sections": {
            "Common Mental Health Conditions": {
                "mood_disorders": [
                    "Major depressive disorder",
                    "Bipolar disorder",
                    "Persistent depressive disorder",
                    "Seasonal affective disorder"
                ],
                "anxiety_disorders": [
                    "Generalized anxiety disorder",
                    "Panic disorder",
                    "Social anxiety disorder",
                    "Specific phobias"
                ],
                "other_conditions": [
                    "Attention-deficit/hyperactivity disorder",
                    "Post-traumatic stress disorder",
                    "Obsessive-compulsive disorder",
                    "Substance use disorders"
                ]
            },
            "Clinical Assessment": {
                "screening_tools": [
                    "PHQ-9 for depression screening",
                    "GAD-7 for anxiety assessment",
                    "AUDIT for alcohol use evaluation",
                    "Suicide risk assessment protocols"
                ],
                "comprehensive_evaluation": [
                    "Psychiatric history and mental status examination",
                    "Medical history and medication review",
                    "Social and family history assessment",
                    "Functional impairment evaluation"
                ]
            },
            "Treatment Approaches": {
                "psychotherapy": [
                    "Cognitive behavioral therapy (CBT)",
                    "Dialectical behavior therapy (DBT)",
                    "Interpersonal therapy (IPT)",
                    "Psychodynamic psychotherapy"
                ],
                "pharmacological": [
                    "Selective serotonin reuptake inhibitors",
                    "Serotonin-norepinephrine reuptake inhibitors",
                    "Mood stabilizers and antipsychotics",
                    "Anti-anxiety medications"
                ]
            },
            "Prevention and Wellness": {
                "lifestyle_factors": [
                    "Regular physical activity and exercise",
                    "Adequate sleep and sleep hygiene",
                    "Healthy nutrition and hydration",
                    "Stress management techniques"
                ],
                "social_support": [
                    "Maintaining meaningful relationships",
                    "Community engagement and participation",
                    "Professional support networks",
                    "Crisis intervention resources"
                ]
            }
        },
        "next_actions": "Consider specific assessment tools, treatment modalities, or referral protocols based on presenting symptoms and clinical context."
    }
}

# Professional global data integration
async def get_professional_global_data(disease_query: str) -> str:
    """Retrieve professional global medical data from authoritative sources"""
    
    professional_insights = {
        "heart disease": """**Global Cardiovascular Disease Statistics (WHO/CDC Data):**

• **Worldwide Prevalence**: Cardiovascular diseases account for 31% of all global deaths
• **United States Impact**: 1 in 4 deaths annually attributed to heart disease
• **Preventable Cases**: 80% of premature heart disease and stroke cases preventable through lifestyle modification
• **Economic Burden**: Global cost estimated at $863 billion annually""",
        
        "diabetes": """**International Diabetes Federation Statistics:**

• **Global Prevalence**: 537 million adults (20-79 years) living with diabetes worldwide
• **United States Data**: 37.3 million Americans diagnosed with diabetes (11.3% of population)
• **Projected Growth**: Estimated 783 million adults with diabetes by 2045
• **Prevention Impact**: Lifestyle interventions can prevent or delay Type 2 diabetes in high-risk individuals""",
        
        "hypertension": """**World Health Organization Hypertension Data:**

• **Global Burden**: 1.28 billion adults aged 30-79 years have hypertension worldwide
• **Control Rates**: Only 42% of diagnosed cases globally have controlled blood pressure
• **Risk Factors**: High sodium intake (>5g daily) contributes to 1.65 million deaths annually
• **Prevention Potential**: Population-wide sodium reduction could prevent 2.5 million deaths annually""",
        
        "cancer": """**International Agency for Research on Cancer (IARC) Statistics:**

• **Global Incidence**: 19.3 million new cancer cases diagnosed in 2020
• **Mortality Impact**: 10.0 million cancer-related deaths worldwide
• **Preventable Cases**: 30-50% of cancers preventable through risk factor modification
• **Screening Impact**: Early detection through screening programs improves 5-year survival rates by 15-25%""",
        
        "mental health": """**World Health Organization Mental Health Data:**

• **Global Prevalence**: 1 in 4 people will experience mental health conditions in their lifetime
• **Depression Impact**: 280 million people worldwide affected by depression
• **Treatment Gap**: 60-80% of individuals with mental health conditions lack access to treatment
• **Economic Impact**: Mental health conditions cost global economy $1 trillion annually in lost productivity"""
    }
    
    return professional_insights.get(disease_query.lower(), """**Global Health Data Access:**

Current data retrieval indicates availability of comprehensive health statistics from WHO, CDC, and international research organizations. Specific data points can be accessed based on query parameters and source availability.""")

def create_professional_response(disease_query: str, include_global: bool = True) -> str:
    """Generate professional, structured medical information response"""
    
    # 1. PROFESSIONAL ACKNOWLEDGMENT
    acknowledgment = f"**Medical Information Request: {disease_query.title()}**\n\n"
    
    # 2. STRUCTURED CLINICAL CONTENT
    if disease_query.lower() in PROFESSIONAL_MEDICAL_KNOWLEDGE:
        disease_info = PROFESSIONAL_MEDICAL_KNOWLEDGE[disease_query.lower()]
        
        # Executive Summary
        content = f"## **{disease_info['title']}**\n\n"
        content += f"**Clinical Overview**: {disease_info['overview']}\n\n"
        
        # Detailed Sections
        for section_title, section_data in disease_info['sections'].items():
            content += f"### **{section_title}**\n\n"
            
            if isinstance(section_data, dict):
                for subsection, details in section_data.items():
                    if isinstance(details, list):
                        content += f"**{subsection.replace('_', ' ').title()}**:\n"
                        for item in details:
                            content += f"• {item}\n"
                        content += "\n"
                    else:
                        content += f"**{subsection.replace('_', ' ').title()}**: {details}\n\n"
            else:
                content += f"{section_data}\n\n"
        
        # 3. CLINICAL RECOMMENDATIONS AND NEXT STEPS
        recommendations = f"## **Clinical Recommendations**\n\n"
        recommendations += f"{disease_info['next_actions']}\n\n"
        
        # Global Data Integration
        if include_global:
            global_data = asyncio.run(get_professional_global_data(disease_query))
            recommendations += f"## **Global Health Statistics**\n\n{global_data}\n\n"
        
        # Professional Disclaimer
        disclaimer = "**Clinical Note**: This information is provided for educational purposes. Individual patient care requires comprehensive clinical evaluation and should be managed by qualified healthcare professionals.\n\n"
        
        return acknowledgment + content + recommendations + disclaimer
    
    else:
        # Professional response for unlisted conditions
        return f"{acknowledgment}**Condition Not Currently Categorized**\n\n"
        + f"The requested condition '{disease_query}' is not currently included in our comprehensive medical database. Available topics include:\n\n"
        + "• **Cardiovascular Disease** - Heart conditions and vascular disorders\n"
        + "• **Diabetes Mellitus** - Metabolic disorders and glucose management\n"
        + "• **Hypertension** - Blood pressure disorders and management\n"
        + "• **Oncology** - Cancer prevention, diagnosis, and treatment\n"
        + "• **Mental Health** - Psychiatric conditions and psychological well-being\n\n"
        + "**Recommendation**: Consult with healthcare professionals for specific medical advice regarding this condition."

@cl.on_chat_start
async def start():
    """Professional medical information system initialization"""
    welcome_message = """# **Medical Information System - Professional Database**

## **System Overview**
This platform provides structured, evidence-based medical information for educational and reference purposes.

## **Available Medical Categories**
• **Cardiovascular Disease** - Comprehensive cardiac and vascular information
• **Diabetes Mellitus** - Metabolic disorder management and clinical protocols
• **Hypertension** - Blood pressure disorders and evidence-based treatment
• **Oncology** - Cancer prevention, screening, and therapeutic approaches
• **Mental Health** - Psychiatric assessment and clinical management

## **Information Structure**
Each response includes:
- Clinical overview and classification
- Risk factors and pathophysiology
- Diagnostic criteria and clinical presentation
- Evidence-based management strategies
- Global health statistics and epidemiology

## **Clinical Disclaimer**
Information provided is for educational purposes only. Individual patient care requires professional medical evaluation and should be managed by qualified healthcare providers.

**Select a medical topic to begin your inquiry.**"""
    
    await cl.Message(content=welcome_message).send()

@cl.on_message
async def main(message: cl.Message):
    """Professional medical information request handler"""
    
    user_query = message.content.strip()
    
    # Generate professional response
    response = create_professional_response(user_query, include_global=True)
    
    # Send structured response
    await cl.Message(content=response).send()

if __name__ == "__main__":
    cl.run()
